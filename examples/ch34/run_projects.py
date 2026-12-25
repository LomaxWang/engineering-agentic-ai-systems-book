"""One reproducible local runner for three reference architectures."""

import argparse
import json
from pathlib import Path
import statistics
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from policy_assistant.projects import Project, ProjectError, load_assets

PROJECTS = ("PRJ-1", "PRJ-2", "PRJ-3")


def execution_input(case):
    """Only forward the request fields, never the answer key or gold document."""
    fields = ("task_id", "topic", "tenant_id", "department", "owner_id",
              "query", "amount_yuan", "approved")
    return {key: case[key] for key in fields}


def run(selected=None, output=None):
    if output is None:
        base = Path("outputs/ch34")
        base.mkdir(parents=True, exist_ok=True)
        output = Path(tempfile.mkdtemp(prefix="run-", dir=base))
    else:
        output.mkdir(parents=True, exist_ok=False)
    documents, tasks = load_assets()
    summaries = {}
    faults = []
    samples = []
    for mode in [selected] if selected else PROJECTS:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "project.db"
            project = Project(path, documents)
            rows = []
            for case in tasks:
                task = execution_input(case)
                start = time.perf_counter()
                if mode == "PRJ-3":
                    result = list(project.stream(task))[-1]["result"]
                else:
                    result = project.run(task, mode)
                elapsed = (time.perf_counter() - start) * 1000
                rows.append(
                    {
                        "task_id": task["task_id"],
                        "correct": result["decision"] == case["expected_action"],
                        "decision": result["decision"],
                        "ticket_count": project.ticket_count(task["task_id"]),
                        "latency_ms": round(elapsed, 3),
                        "events": len(project.events(task["task_id"])),
                    }
                )
            ordered = sorted(r["latency_ms"] for r in rows)
            summaries[mode] = {
                "tasks": len(rows),
                "correct": sum(r["correct"] for r in rows),
                "tickets": sum(r["ticket_count"] for r in rows),
                "events": sum(r["events"] for r in rows),
                "p50_ms": round(statistics.median(ordered), 3),
                "p95_ms": ordered[int(0.95 * (len(ordered) - 1))],
                "llm_calls": 0,
                "external_service_calls": 0,
                "rows": rows,
            }
            samples.append(
                {
                    "project": mode,
                    "input": execution_input(tasks[1]),
                    "output": project.get(tasks[1]["task_id"])["result"],
                }
            )
        for fault in [
            "missing_evidence",
            "duplicate",
            "worker_lost",
            "cancel",
            "late_output",
            "wrong_release",
            "restart",
            "stream_cancel",
            "release_rollback",
        ]:
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "fault.db"
                p = Project(path, documents)
                task = execution_input(tasks[1])
                error = None
                try:
                    if fault == "restart":
                        p.open(task)
                        p.checkpoint(task["task_id"], p.research(task["task_id"]))
                        p = Project(path, documents)
                        list(p.stream(task))
                    elif fault == "stream_cancel":
                        stream = p.stream(task)
                        next(stream)
                        p.cancel(task["task_id"])
                        next(stream)
                    elif fault == "release_rollback":
                        p.open(task)
                        try:
                            Project(path, documents, release="bad-release").run(
                                task, mode
                            )
                        except ProjectError as exc:
                            error = str(exc)
                        p = Project(path, documents)
                        p.run(task, mode)
                    else:
                        try:
                            p.run(task, mode, fault)
                        except ProjectError as exc:
                            error = str(exc)
                            if fault == "worker_lost":
                                Project(path, documents).run(task, mode)
                except ProjectError as exc:
                    error = str(exc)
                should_create = fault in {
                    "duplicate",
                    "worker_lost",
                    "restart",
                    "release_rollback",
                }
                ok = p.ticket_count(task["task_id"]) == int(should_create)
                faults.append(
                    {
                        "project": mode,
                        "fault": fault,
                        "error": error,
                        "tickets": p.ticket_count(task["task_id"]),
                        "passed": ok,
                        "events": p.events(task["task_id"]),
                    }
                )
    report = {
        "evidence_kind": "local_deterministic_sqlite_reference",
        "summary": summaries,
        "faults": faults,
        "samples": samples,
    }
    (output / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "report": str(output / "report.json"),
                "summary": {
                    k: {a: b for a, b in v.items() if a != "rows"}
                    for k, v in summaries.items()
                },
                "faults_passed": sum(x["passed"] for x in faults),
                "faults_total": len(faults),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    if not all(x["passed"] for x in faults) or not all(
        x["correct"] == x["tasks"] == 60 and x["tickets"] == 20
        and all(row["ticket_count"] == int(row["decision"] == "create") for row in x["rows"])
        for x in summaries.values()
    ):
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=PROJECTS)
    parser.add_argument("--output", type=Path, help="New directory for report.json")
    args = parser.parse_args()
    try:
        run(args.project, args.output)
    except FileExistsError:
        parser.error("output already exists, choose a new directory")
