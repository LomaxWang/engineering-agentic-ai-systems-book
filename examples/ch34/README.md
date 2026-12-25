# Chapter 34 · Capstone projects and reference architectures

All three architectures use the [same policy data](../policy_assistant/data_card.json) and [SQLite implementation](../policy_assistant/projects.py). Run from the repository root with Python 3.12. The comparison uses no external services or credentials.

## Inspect a single request

```sh
python examples/ch34/run_task.py --project PRJ-1 --task T01-1
python examples/ch34/run_task.py --project PRJ-2 --task T01-1
python examples/ch34/run_task.py --project PRJ-3 --task T01-1
```

| Project | What to inspect |
| --- | --- |
| PRJ-1 | A single controller uses evidence `P01@2#1` and creates `ticket:T01-1`. |
| PRJ-2 | Two handoffs transfer the task from research to verification to execution. The remaining budgets are 2 and 1. |
| PRJ-3 | The stream emits `evidence_ready` before `completed`. The database records a checkpoint. |

Each invocation starts with an empty temporary database. To test redelivery, add `--database outputs/ch34/prj1.sqlite3` to the first command and run it twice. Expect one ticket and one acceptance event. Use a separate database per architecture. Task `T01-0` returns `hold` with no ticket. For PRJ-3, adding `--cancel-after-evidence` in a fresh database rejects the pending write with `late_generation` and exit code 2.

## Reproduce the comparison

```sh
python examples/ch34/run_projects.py
python examples/ch34/run_projects.py --project PRJ-2 --output outputs/ch34/roles
```

The first command creates a unique run directory under `outputs/ch34/`. The second requires a new destination. Each report checks 60 decisions and 20 tickets per architecture plus nine fault cases per architecture. A fault check compares ticket counts. It cannot identify the cause of a rejection on its own. Review the event trace for that purpose.

The [archived report](results/report.json) preserves the original timings. The original driver forwarded complete rows including reference fields. The current driver forwards only request fields. Decision counts can be checked again, but wall times depend on the host and run. The [action pipeline](../action_pipeline/) and the [Chapter 36 runtime](../ch36/) have distinct fixtures and controls.
