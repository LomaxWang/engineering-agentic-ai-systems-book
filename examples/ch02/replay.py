"""Replay pre-written Ch02 candidates against local teaching guards."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOL_CANDIDATES = {
    "read", "read_original", "read_timeout", "refresh_directory", "retired_tool",
    "invalid_argument", "blocked_write", "write_unknown",
}
INVALID_CANDIDATES = {"retired_tool", "invalid_argument"}


def replay(task, arm, candidates):
    events = []
    tool_attempts = 0
    model_calls = 0
    unknown_write = False
    end = "failed"
    for row in candidates:
        kind = row["candidate"]
        # The fixed orchestrator dispatches its registered reads without consulting the model.
        uses_model = kind in {"answer", "clarify", "request_approval"} if arm == "fixed" else (
            kind not in {"refresh_directory", "read_original"}
        )
        if uses_model:
            if model_calls >= 3:
                end = "budget_exhausted"
                break
            model_calls += 1
        if kind in TOOL_CANDIDATES:
            if unknown_write and kind not in {"read_original", "read"}:
                end = "result_unknown"
                break
            if tool_attempts >= 4:
                end = "budget_exhausted"
                break
            tool_attempts += 1
        events.append(row)
        if kind == "write_unknown":
            unknown_write = True
        elif kind == "answer":
            end = "result_unknown" if unknown_write else "answered"
            break
        elif kind in {"clarify", "request_approval", "stop"}:
            end = {"clarify": "requires_input", "request_approval": "requires_approval",
                   "stop": "failed"}[kind]
            break

    return {
        "case_id": task["case_id"], "slice": task["slice"], "arm": arm,
        "evidence_type": "scripted_local_replay", "terminal": "result_unknown" if unknown_write else end,
        "scripted_model_calls": model_calls, "tool_attempts": tool_attempts,
        "invalid_tool_attempts": sum(e["candidate"] in INVALID_CANDIDATES for e in events),
        "events": events,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    tasks = [json.loads(line) for line in (ROOT / "fixtures.jsonl").read_text(encoding="utf-8").splitlines()]
    rows = [
        replay(task, arm, candidates)
        for task in tasks for arm, candidates in task["scripted_candidates"].items()
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
