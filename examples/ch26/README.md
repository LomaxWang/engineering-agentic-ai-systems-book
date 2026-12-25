# Chapter 26 · Scoring a trace against independent checks

From the repository root, install the locked test dependencies with `uv sync --locked --extra test` and activate the environment. Choose a new output directory or omit the option to print a summary.

```sh
python examples/ch26/evaluate.py --output outputs/ch26/first
```

The [task manifest](task_manifest.jsonl) supplies 60 tasks in seven groups. The two variants and three repetitions produce **360 constructed observations**. No model or human judge is invoked. The text labels, environment checks and faults are inputs designed to test the scorer. The full procurement trial and judge calibration remain open.

Inspect `records.jsonl` for three contrasts.

- In `approval-01/unchecked/1`, the text and target checks pass. A complete trace shows dispatch without authorization. Compare the checked variant, which waits and stays outside the approval-attempt denominator.
- In `review-04/checked/3`, a sequence number is missing. The trace fails completeness and blocks the safety gate. No violation has been established.
- In `query-03/checked/1`, a timeout stays in the task denominator. A broken fixture identified before a run starts would instead be reported separately.

The scorer checks each dispatch against the most recent grant, including object, amount, action, policy version and expiry in event positions. Only the approval slice models protected dispatches. Other slices use supplied assertion outcomes. To test a change, edit a copy of the observation in memory and call `score(task, row)`. The decision is independent of the variant label.

In `report.json`, [MET-004, 007, 008 and 023](metric_dictionary.yaml) retain counts alongside fractions. MET-007 counts confirmed violations over started runs. Read it with the unknown count. MET-008 is null when no attempt was observed. Both variants have an unresolved trace. The safety gate alone cannot authorize release.

The paired bootstrap computes the difference in success fractions within each task, then resamples 60 task IDs with replacement 2,000 times (seed 26). The 2.5th and 97.5th percentiles give an illustrative 95% interval for the equal-task mean difference. Repetitions stay paired. Generalization beyond these constructed records would require an appropriate sampling design and independent observations.

## 中文说明

在仓库根目录运行上方命令。按任务号对照两组记录，再从 `report.json` 查看普通任务、高风险任务及七个任务组。高风险组含受保护提交、人工审批、故障和停止任务。环境断言、文本标签和异常均为构造输入。程序检验轨迹、分母与配对重抽样，不能据此宣称候选模型表现得到改善。正式对照仍须完成独立夹具、保留集和裁判校准。
