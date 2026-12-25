# Model and systems studies · 第5—8章与第28—30章

The chapter folders contain synthetic inputs, schemas and worked examples. The [study records](studies/README.md) include a frozen model run and separate local simulations. The CPU records use simulated costs and latencies. They do not measure a hosted model or a production service.

| Chapter | Inputs and checks | Evidence |
| --- | --- | --- |
| [5](ch05/) | Prompt layout and refund review | 60 model calls |
| [6](ch06/) | Context assembly, structured outputs and authorization | 90 model calls |
| [7](ch07/) | Routing under capability and budget constraints | 180 simulated runs |
| [8](ch08/) | Reasoning and candidate verification | 150 model calls |
| [28](ch28/) | Failure handling and recovery | 24 simulated runs |
| [29](ch29/) | Policy enforcement and normal task completion | 160 simulated runs |
| [30](ch30/) | Monitoring and rollback | 4 simulated runs |

## Offline checks

Run from the repository root. These checks use the saved results without contacting a model provider.

```sh
uv run --extra test python examples/model_studies/check_assets.py
uv run --extra test pytest tests/test_model_examples.py tests/test_model_studies.py
```

[中文实验报告](studies/experiment_report_2026-12-02.md)分别记录 300 次模型调用和 368 条模拟记录。以上命令可离线核对已保存的结果。重新执行实验前请另存工作副本，以免覆盖原始记录。
