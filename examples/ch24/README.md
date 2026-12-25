# Chapter 24 · Streaming interruption measurements

Run the following commands from the repository root with Python 3.12. Each script creates a fresh directory under `outputs/ch24/`. The [archived measurements](results/) remain unchanged.

```sh
python examples/ch24/stream_interrupt_demo.py
python examples/ch24/realtime_sse_benchmark.py
```

| Experiment | Inputs and measurements | Limit |
| --- | --- | --- |
| Discrete events | 40 cases × 3 strategies. Inspect `interrupt_timeline.jsonl` and `results/ch24_summary.json`. | Time is simulated. |
| Loopback SSE | 36 local HTTP streams. Compare the per-trial JSONL records with the summary in `results/`. | Wall time depends on the machine. No provider is involved. |
| Live SSE, optional | The [recorded run](results/live_llm_sse_wallclock.json) contains five trials per strategy. The client requests interruption after 20 content chunks. | The model name identifies the configured endpoint alias. Neither server-side termination nor final billing can be inferred from a client disconnect. |

The optional `live_api_sse_benchmark.py` sends requests to an external provider and may incur charges. It requires a provider key, an explicit model identifier and an HTTPS endpoint. Keep credentials outside the repository. The offline checks do not require live access.

## 第24章 流式控制与打断延迟

[中文正文](../../docs/zh/part6/ch24_streaming_interrupts.md) · [English chapter](../../docs/en/part6/ch24_streaming_interrupts.md)

前两条命令分别执行确定性模拟和本地回环测量，输出目录随运行创建。可见停止按最后一段过时内容的渲染时间计算。生产者退出、迟到的工具回调和缓冲清理需要分别检查。客户端关闭连接不能证明远端已停止计算或计费，也不能撤回已经提交的外部操作。

在线实验为可选项，使用环境变量 `OPENAI_API_KEY`、`OPENAI_MODEL` 和 `OPENAI_BASE_URL`，可能产生费用。比较历史数据时须记录服务版本和运行条件。
