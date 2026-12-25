"""Open-loop, local asyncio benchmark of a bounded quote service. No network I/O."""

import argparse
import asyncio
from collections import Counter
import json
from math import ceil, isclose, isfinite
from pathlib import Path
from random import Random

import yaml

PROFILE = yaml.safe_load(Path(__file__).with_name("load_profile.yaml").read_text())
LEVELS = {x["id"]: x["arrivals"] for x in PROFILE["load_levels"]}
VARIANTS = {x["id"]: x for x in PROFILE["execution_variants"]}


def capacity(profile, connections):
    mix = profile["task_mix"].values()
    if not isclose(sum(t["weight"] for t in mix), 1) or connections < 1:
        raise ValueError("Invalid mix or pool size")
    calls = sum(t["weight"] * t["quote_calls"] for t in mix)
    demand = calls * profile["example_tool"]["assumed_service_seconds"]
    return dict(
        calls_per_task=calls,
        connection_seconds=demand,
        ideal_tasks_per_min=60 * connections / demand,
        peak_utilization=profile["reference_peak"] * demand / (60 * connections),
    )


def percentiles(values):
    data = sorted(values)
    return {
        "n": len(data),
        **{f"p{p}": data[ceil(p * len(data) / 100) - 1] if data else None for p in (50, 95, 99)},
    }


def arrivals(profile, level):
    """Absolute deadlines in profile seconds. Never wait for a response to issue work."""
    warm, steady = profile["warmup_seconds"], profile["steady_seconds"]
    phases = [(0, warm, level), (warm, steady, level)]
    if level == "burst":
        burst = profile["workloads"]["burst"]
        peak = burst["peak_seconds"]
        phases = [
            (0, warm, burst["before"]),
            (warm, peak, burst["peak"]),
            (warm + peak, steady - peak, burst["after"]),
        ]
    rng = Random(profile["seed"])
    mix = profile["task_mix"]
    weights = [x["weight"] for x in mix.values()]
    rates = {x["id"]: x["arrivals"] for x in profile["load_levels"]}
    for offset, duration, name in phases:
        for i in range(ceil(duration * rates[name] / 60)):
            kind = rng.choices(list(mix), weights)[0]
            yield offset + i * 60 / rates[name], kind, mix[kind]["quote_calls"]


async def measure(profile, level, variant, connections, scale, worker_count=8):
    """Hold the task worker count fixed when changing the shared call limit."""
    loop = asyncio.get_running_loop()
    pool = asyncio.Semaphore(connections)
    queue = asyncio.Queue(maxsize=variant["queue_capacity"])
    width = variant["per_task_concurrency"]
    service = profile["example_tool"]["assumed_service_seconds"] * scale
    rows = []
    plan = list(arrivals(profile, level))
    start = loop.time()

    def now():
        return loop.time() - start

    async def quote(index, local, log):
        async with local:
            request = now()
            async with pool:
                call = dict(index=index, requested=request, start=now())
                await asyncio.sleep(service)
                call["end"] = now()
                log.append(call)
                return index

    async def worker():
        while True:
            row = await queue.get()
            row["start"] = now()
            local = asyncio.Semaphore(width)
            expected = list(range(row["calls"]))
            received = await asyncio.gather(*(quote(i, local, row["log"]) for i in expected))
            row.update(end=now(), status="success" if received == expected else "error")
            queue.task_done()

    workers = [asyncio.create_task(worker()) for _ in range(worker_count)]
    try:
        for i, (when, kind, calls) in enumerate(plan):
            await asyncio.sleep(max(0, when * scale - now()))
            row = dict(id=i, planned=when * scale, arrival=now(), kind=kind, calls=calls, log=[])
            rows.append(row)
            try:
                queue.put_nowait(row)
            except asyncio.QueueFull:
                row.update(status="rejected", end=now())
        stop = (profile["warmup_seconds"] + profile["steady_seconds"]) * scale
        await asyncio.sleep(max(0, stop - now()))
        await asyncio.sleep(max(0, stop + profile["cooldown_seconds"] * scale - now()))
        # Observe late completions without extending the throughput window.
        drained = asyncio.create_task(queue.join())
        workers.append(drained)
        finished, _ = await asyncio.wait(workers, return_when=asyncio.FIRST_COMPLETED)
        for job in finished:
            job.result()
    finally:
        for w in workers:
            w.cancel()
        await asyncio.gather(*workers, return_exceptions=True)
    return rows


def summarize(rows, start, end):
    """Rates use the same half-open window with different event timestamps."""

    def inside(t):
        return start <= t < end

    def queue_at(boundary):
        return sum(r["arrival"] < boundary <= r["start"] for r in rows if "start" in r)

    cohort = [r for r in rows if inside(r["arrival"])]
    admitted = [r for r in cohort if "start" in r]
    completed = [r for r in rows if inside(r["end"]) and r["status"] == "success"]
    ok = [r for r in cohort if r["status"] == "success"]
    minutes = (end - start) / 60

    def latency(group):
        return percentiles(r["end"] - r["arrival"] for r in group)

    return {
        "window_seconds": [start, end],
        "planned": sum(inside(r["planned"]) for r in rows),
        "received": len(cohort),
        "statuses": dict(Counter(r["status"] for r in cohort)),
        "arrival_per_min": len(cohort) / minutes,
        "successful_completions": len(completed),
        "successful_per_min": len(completed) / minutes,
        "failure_fraction": 1 - len(ok) / len(cohort) if cohort else None,
        "pending_at_end": sum(r["end"] >= end for r in cohort),
        "queue_start": queue_at(start),
        "queue_end": queue_at(end),
        "enqueued": len(admitted),
        "dequeued": sum(inside(r["start"]) for r in rows if "start" in r),
        "send_lag_s": percentiles(r["arrival"] - r["planned"] for r in cohort),
        "queue_wait_s": percentiles(r["start"] - r["arrival"] for r in admitted),
        "pool_wait_s": percentiles(c["start"] - c["requested"] for r in admitted for c in r["log"]),
        "success_latency_s": latency(ok),
        "success_latency_s_by_class": {
            k: latency(r for r in ok if r["kind"] == k) for k in ("short", "medium", "long")
        },
        "all_status_latency_s": latency(cohort),
    }


async def run(args):
    variant = VARIANTS[args.variant]
    levels = (
        PROFILE["workloads"][args.level]
        if args.level in ("staircase", "mixed_capacity_check")
        else [args.level]
    )
    warm = PROFILE["warmup_seconds"] * args.scale
    end = (PROFILE["warmup_seconds"] + PROFILE["steady_seconds"]) * args.scale
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
    report = dict(
        source="local asyncio sleep, wall seconds",
        scale=args.scale,
        variant=variant,
        connections=args.connections,
        workers=args.workers,
        profile=PROFILE,
        unscaled_model=capacity(PROFILE, args.connections),
        levels={},
    )
    print("Unscaled analytical estimate:", report["unscaled_model"])
    for level in levels:
        rows = await measure(PROFILE, level, variant, args.connections, args.scale, args.workers)
        stats = summarize(rows, warm, end)
        stats["past_cooldown"] = sum(
            r["end"] >= end + PROFILE["cooldown_seconds"] * args.scale for r in rows
        )
        report["levels"][level] = stats
        print(level, json.dumps(stats))
        if args.output:
            (args.output / f"{level}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    if args.output:
        (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--level", choices=[*LEVELS, "staircase", "mixed_capacity_check", "burst"], default="peak"
    )
    parser.add_argument("--variant", choices=VARIANTS, default="bounded_small_queue")
    parser.add_argument(
        "--connections", type=int, default=PROFILE["example_tool"]["concurrent_connections"]
    )
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--scale", type=float, default=0.01, help="Wall seconds per profile second")
    parser.add_argument("--output", type=Path, help="New directory for events and report")
    args = parser.parse_args()
    if not isfinite(args.scale) or args.scale <= 0 or min(args.connections, args.workers) < 1:
        parser.error("scale, workers and connections must be positive and finite")
    asyncio.run(run(args))
