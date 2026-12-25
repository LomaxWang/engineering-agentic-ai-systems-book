"""Run one Chapter 34 task against one of the three local architectures."""

import argparse
import json
from pathlib import Path
import sqlite3
import tempfile

if __package__:
    from .run_projects import PROJECTS, Project, ProjectError, execution_input, load_assets
else:
    from run_projects import PROJECTS, Project, ProjectError, execution_input, load_assets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=PROJECTS, required=True)
    parser.add_argument("--database", type=Path, help="Persist state in a project-specific SQLite file")
    parser.add_argument("--task", default="T01-1")
    parser.add_argument("--release", default="teaching-0.1")
    parser.add_argument(
        "--fault",
        choices=[
            "missing_evidence",
            "duplicate",
            "worker_lost",
            "cancel",
            "late_output",
            "wrong_release",
        ],
    )
    parser.add_argument("--cancel-after-evidence", action="store_true")
    args = parser.parse_args()
    if args.cancel_after_evidence and (args.project != "PRJ-3" or args.fault):
        parser.error("--cancel-after-evidence requires PRJ-3 without --fault")
    docs, tasks = load_assets()
    task = next((t for t in tasks if t["task_id"] == args.task), None)
    if task is None:
        parser.error("unknown task")
    task = execution_input(task)
    if args.database is None:
        with tempfile.TemporaryDirectory() as tmp:
            execute(args, Path(tmp) / "project.sqlite3", docs, task)
    else:
        args.database.parent.mkdir(parents=True, exist_ok=True)
        execute(args, args.database, docs, task)


def execute(args, database, docs, task):
    # A completed task is cached by ID. Never reuse that result across architectures.
    with sqlite3.connect(database) as db:
        tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if tables and "architecture" not in tables:
            raise SystemExit("Choose a new database for this project.")
        db.execute("CREATE TABLE IF NOT EXISTS architecture (id INTEGER PRIMARY KEY, mode TEXT)")
        db.execute("INSERT OR IGNORE INTO architecture VALUES (1, ?)", (args.project,))
        if db.execute("SELECT mode FROM architecture WHERE id=1").fetchone()[0] != args.project:
            raise SystemExit("Use a separate database for each project.")
    project = Project(database, docs, args.release)
    mode = args.project
    try:
        if mode == "PRJ-3" and not args.fault:
            stream = project.stream(task)
            for event in stream:
                print(json.dumps(event, ensure_ascii=False), flush=True)
                if args.cancel_after_evidence and event["kind"] == "evidence_ready":
                    project.cancel(task["task_id"])
        else:
            print(json.dumps(project.run(task, mode, args.fault), ensure_ascii=False))
    except ProjectError as exc:
        print(
            json.dumps(
                {"status": "rejected", "reason": str(exc), "task_id": task["task_id"]},
                ensure_ascii=False,
            )
        )
        raise SystemExit(2)
    print(
        json.dumps(
            {
                "ticket": project.query_ticket(task["task_id"]),
                "events": project.events(task["task_id"]),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
