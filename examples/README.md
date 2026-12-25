# Companion code and data · 代码与数据

[English chapter index](../docs/en/asset_contract.md) · [中文逐章索引](../docs/zh/asset_contract.md)

## Choosing an implementation

| Chapters | Purpose | Entry point |
| --- | --- | --- |
| 9–13 | Trace a request from planning to an independent check of its effects | [Action pipeline](action_pipeline/) |
| 16 and 34 | Inspect the common policy corpus, retrieval routines and task contracts | [Policy assistant](policy_assistant/) |
| 34 | Compare PRJ-1, PRJ-2 and PRJ-3 on the same 60 tasks | [Project comparison](ch34/) |
| 36–39 | Recover after a committed write, test the runtime and exercise deployment controls | [Reference runtime](ch36/) and [tests](ch37/) |

第34章提供三种架构的统一入口。第9—13章的行动流程和第36章的运行时采用各自的任务与验收条件。项目编号相同，实验结果仍需分开统计。

## Running local examples

Run from the repository root with Python 3.12 and SQLite. The Chapter 34 comparison requires only the standard library. For tests, install the dependencies once with `uv sync --locked --extra test` and activate the resulting environment.

```sh
python examples/ch34/run_task.py --project PRJ-2 --task T01-1
python examples/ch34/run_projects.py
python -m examples.action_pipeline.cli regression
python examples/ch36/run.py reproduce --output outputs/ch36-first
python -m pytest examples/ch37/tests
```

Use a fresh output directory for the Chapter 36 command. The three Chapter 34 variants each produce 20 tickets. The action pipeline checks 18 scenarios. The runtime tests inspect persisted effects separately from the agent's report. Use a working copy for experiments that write to their own results directory. Remote model requests are optional, may incur charges and cannot guarantee the same responses as the archived runs.

## Other resources by chapter

| Chapters | Resources |
| --- | --- |
| 1–4 | [Requirements](ch01/), [replay](ch02/), [contracts](ch03/), [lifecycle](ch04/) |
| 5–8, 28–30 | [Model responses and local simulations](model_studies/) |
| 9–13 | [Planning](ch09/), [revision](ch10/), [tools](ch11/), [actions](ch12/), [verification](ch13/) |
| 14–17 | [State](ch14/), [memory](ch15/), [retrieval](ch16/), [adaptation](ch17/) |
| 18–21 | [Organization simulation](ch18/), [runtime role contracts](ch36/fixtures/study/role_contracts.json), [coordination, voting and interaction studies](ch36/STUDIES.md) |
| 22–25 | [Runtime](ch22/), [sessions](ch23/), [stream interruption](ch24/), [multimodal coordination](ch25/) |
| 26–27 | [Trace scoring and paired bootstrap](ch26/), [local load test and capacity model](ch27/) |
| 31–35 | [Software and research](ch31/), [domain cases](ch32/), [adoption](ch33/), [architectures](ch34/), [open questions](ch35/) |
| 36–39 | [Environment](ch36/), [testing](ch37/), [regression](ch38/), [deployment](ch39/) |
| Appendices D and G | [Deployment records](ch36/reports/study_20261120/deploy/) and [recovery cases](appendix_g/) |

The [repository license](../LICENSE) covers the materials released under its terms. Check individual notices for external models, software and data. Some fixtures and archived reports retain the original Chinese text so that input values and checksums remain reproducible.
