import asyncio

import pytest

from examples.ch27.benchmark import (
    PROFILE,
    VARIANTS,
    arrivals,
    capacity,
    measure,
    percentiles,
    summarize,
)


def test_model_and_nearest_rank():
    estimate = capacity(PROFILE, 8)
    assert estimate["calls_per_task"] == pytest.approx(1.8)
    assert estimate["connection_seconds"] == pytest.approx(1.35)
    assert estimate["ideal_tasks_per_min"] == pytest.approx(8 * 60 / 1.35)
    assert percentiles(range(60, 0, -1)) == {"n": 60, "p50": 30, "p95": 57, "p99": 60}
    assert percentiles([])["p99"] is None


def test_seeded_open_loop_plan_and_burst():
    plan = list(arrivals(PROFILE, "peak"))
    assert plan == list(arrivals(PROFILE, "peak"))
    assert len(plan) == 720 and plan[-1][0] == 359.5
    burst = list(arrivals(PROFILE, "burst"))
    assert sum(60 <= t < 90 for t, *_ in burst) == 96
    assert sum(t >= 90 for t, *_ in burst) == 162


def test_count_arrivals_and_completions_by_different_timestamps():
    def row(t, start, end):
        r = dict(kind="short", planned=t, arrival=t, end=end, log=[])
        if start is None:
            return dict(r, status="rejected")
        return dict(r, start=start, status="success")

    rows = [
        row(8, 10, 11),
        row(9, 9, 10),
        row(10, 10, 20),
        row(11, 22, 24),
        row(12, None, 12),
        row(20, 20, 21),
    ]
    report = summarize(rows, 10, 20)
    assert report["received"] == 3
    assert report["successful_completions"] == 2
    assert report["successful_per_min"] == 12
    assert report["failure_fraction"] == pytest.approx(1 / 3)
    assert report["pending_at_end"] == 2
    assert report["queue_start"] == report["queue_end"] == 1
    assert report["enqueued"] == report["dequeued"] == 2
    assert report["success_latency_s"]["p95"] == 13
    assert report["all_status_latency_s"]["n"] == 3


def test_pool_limit_and_complete_event_logs():
    rows = asyncio.run(measure(PROFILE, "low", VARIANTS["bounded_small_queue"], 1, 0.001))
    calls = sorted((c["start"], c["end"]) for r in rows for c in r["log"])
    assert len(rows) == 72 and calls
    assert all(end <= following for (_, end), (following, _) in zip(calls, calls[1:]))
    assert all(r["status"] == "rejected" or len(r["log"]) == r["calls"] for r in rows)
