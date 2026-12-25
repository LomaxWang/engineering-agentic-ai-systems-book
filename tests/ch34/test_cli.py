"""Exercise Chapter 34 through the same CLI that readers use."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parents[2] / "examples/ch34"


def invoke(path, *args, code=0):
    result = subprocess.run([sys.executable, str(HERE / "run_task.py"), "--database",
                             str(path), *args], capture_output=True, encoding="utf-8")
    assert result.returncode == code, result.stderr
    return [json.loads(line) for line in result.stdout.splitlines()]


@pytest.mark.parametrize("project", ["PRJ-1", "PRJ-2", "PRJ-3"])
def test_run_and_redelivery(tmp_path, project):
    path = tmp_path / "run.db"
    cmd = ["--project", project, "--task", "T01-1"]
    run = invoke(path, *cmd)
    assert run[-1]["ticket"]["ticket_id"] == "ticket:T01-1"
    assert invoke(path, *cmd)[-1] == run[-1]
    assert invoke(path, "--project", project, "--task", "T01-0")[-1]["ticket"] is None
    events = run[-1]["events"]
    assert sum(e["kind"] == "accepted" for e in events) == 1
    if project == "PRJ-2":
        assert [e["payload"]["remaining_steps"] for e in events if e["kind"] == "handoff"] == [2, 1]
    if project == "PRJ-3":
        assert [x["kind"] for x in run[:-1]] == ["evidence_ready", "completed"]
        assert invoke(path, *cmd, "--release", "other", code=2)[0]["reason"] == "release_mismatch"


def test_cancel_and_reopen(tmp_path):
    path = tmp_path / "run.db"
    args = ["--project", "PRJ-3", "--task", "T01-1"]
    result = invoke(path, *args, "--cancel-after-evidence", code=2)
    assert result[-1]["reason"] == "late_generation"
    assert invoke(path, *args, code=2)[0]["reason"] == "cancelled"
    with sqlite3.connect(path) as db:
        assert db.execute("SELECT count(*) FROM tickets").fetchone() == (0,)


def test_report_never_overwrites_an_existing_directory(tmp_path):
    report = tmp_path / "report.json"
    report.write_text("original")
    result = subprocess.run([sys.executable, str(HERE / "run_projects.py"), "--output",
                             str(tmp_path)], capture_output=True, text=True)
    assert result.returncode == 2 and "output already exists" in result.stderr
    assert report.read_text() == "original"


def test_database_cannot_mix_architectures(tmp_path):
    path = tmp_path / "run.db"
    invoke(path, "--project", "PRJ-1")
    invoke(path, "--project", "PRJ-2", code=1)
    assert invoke(path, "--project", "PRJ-1")[-1]["ticket"]["ticket_id"] == "ticket:T01-1"
