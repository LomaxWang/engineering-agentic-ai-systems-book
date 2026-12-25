# Chapter 18 · Scheduling work across roles

Run from the repository root with Python 3.12. The program uses the standard library. Omit `--output` for a summary or select a new filename to retain every event.

```sh
python examples/ch18/organization.py --output outputs/ch18/first.json
```

[The contract](contract.json) separates the right to delegate from permission to perform a step. Only one role can close a task. The simulator first checks the delegation depth and grant, then checks the actor's direct rights at each stage. Each root has 80 units, including four reserved for recovery. Overlapping work consumes separate reservations.

[The twelve tasks](tasks.json) instantiate the policy sets and labels in Table 18.5. The supplementary facts are synthetic. For P05 and P06, the permitted region and cost center are `local` and `HQ`. The evaluator reads the facts and evidence. The acceptance check reads the expected labels and unmet policy IDs separately.

| Schedule | Accepted | Messages | Work | Sequential ticks |
| --- | ---: | ---: | ---: | ---: |
| Single | 12 | 0 | 390 | 390 |
| Supervisor | 12 | 96 | 510 | 418 |
| Peers | 12 | 120 | 534 | 398 |

Find T12 in `runs` and compare each role's start and end ticks. In `faults`, the lost read costs 34 units over 25 ticks, excess delegation depth costs 2 over 2, and missing ownership costs 0 over 0. All three prevent closure. The simulation models logical time and local permissions. It makes no claims about model quality or external access enforcement.

## 中文说明

按表 18.5 的任务顺序查看三种排程。事件中的 `spent_at_start` 是启动前累计支出，`reserved_after_start` 是加入本阶段后的在途预留总额。两者之和不得超过常规预算 76。T12 的失联故障保留已经取得的证据，按接纳时的成本结算读取，再由主管使用恢复预算升级。第 36 章运行时另用独立的角色契约。
