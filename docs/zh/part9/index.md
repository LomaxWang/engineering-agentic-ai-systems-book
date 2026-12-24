# 第九篇：工程实践、可运行代码与测试

一次运行成功后，仍有几个彼此不同的问题。换一个环境能否复现结果？修改组件后，原有行为是否保持？故障发生时，系统能否恢复？发布失败后，哪些变更可以回滚？第36—39章分别以环境记录、分层测试、回归与故障注入、发布演练回答这些问题。

## 参考实现与架构比较的关系

[第34章](../part8/ch34_capstone_reference_architectures.md)用 50 份政策和 60 项费用申请比较三种架构。本篇沿用 PRJ-1、PRJ-2、PRJ-3 的编号，另以 `examples/ch36/src/book_reference/` 为共享实现。第36章从一项申请和两条政策出发，使提案、批准、写入和恢复的先后次序可以逐项核对。后续各章按验证目标分别构造测试数据。

两篇的差异在故障恢复时最为明显。第34章中，进程在提交前中断，恢复时还可以重新核验申请。第36章中，工单已写入，客户端却未收到确认。此时必须先查明原操作的结果，直接发起新操作可能造成重复写入。

## 从运行环境到发布验收

1. **环境锁定与基线复现（第36章）**。运行清单、依赖锁与内容摘要让已登记的配置变化可核查。未登记的环境覆盖和旧数据库仍可能改变结果。
2. **分层行为测试（第37章）**：以单元测试、集成测试与本地端到端断言守住幂等、授权、恢复与取消等业务后置条件。
3. **切片回归与故障注入（第38章）**：将黄金风险切片、OpenTelemetry GenAI 风格轨迹断言与 9 类沙箱故障注入接入自动质量门禁。
4. **预发布演练与五要素回滚（第39章）**：将构建、测试、回归、安全检查、审批、预发布双向冒烟以及覆盖入口、代码、配置、权限缓存与数据对账的回滚流程组织为持续交付流水线。

## 章节与工程产物地图

| 章节 | 工程目标与主要可运行产物 | 示例入口 |
| --- | --- | --- |
| [第36章 参考实现架构、配置与可复现环境](ch36_reference_implementation.md) | 共享参考核心 `book_reference/`、运行清单、依赖锁、内容摘要与三类项目最小切片 | `examples/ch36/` |
| [第37章 智能体单元测试、集成测试与端到端测试](ch37_agent_testing.md) | 30 项固定行为夹具、分层测试套件、可失败缺陷对照与结构化测试报告 | `examples/ch37/` |
| [第38章 评估回归、故障注入与可观测测试](ch38_regression_fault_injection.md) | 12 项黄金风险切片、三类受控回归拦截、五条轨迹断言与 9 类沙箱故障注入 | `examples/ch38/` |
| [第39章 部署演练、持续交付与工程综合实践](ch39_deployment_continuous_delivery.md) | 三种环境阶段配置、七阶段交付门禁、四项预发布回滚演练与 交付验收依据 | `examples/ch39/` |

## 离线基线与适用边界

本篇基础运行路径均采用无密钥、可离线运行的确定性模拟端点与原创夹具，不依赖外部付费账号或专有云平台。接入真实外部模型或分布式基础设施属于扩展验证路径，需单独记录模型版本、价格日期、预算、重复波动与环境隔离边界，不能将确定性控制逻辑门禁通过解释为真实模型准确率或生产集群容量验证。

在仓库根目录使用 uv 准备 Python 3.12 与锁定依赖，首次安装可能需要联网。以下命令使用新的基线输出目录，并会覆盖第38、39章同名报告，复跑前应保留归档副本。

```shell
uv sync --locked --extra test --python 3.12
uv run --project examples/ch36 --python 3.12 --locked python examples/ch36/run.py reproduce --output outputs/ch36-first
uv run --locked --extra test python examples/ch39/verify_ch36_assets.py
uv run --locked --extra test pytest examples/ch37/tests
uv run --locked --extra test python examples/ch38/regression_runner/runner.py
uv run --locked --extra test python examples/ch39/drill_runner.py
uv run --locked --extra test pytest tests/ch38_39
```

## 跨章与附录回链

异步运行时、持久会话与流式打断设计见[第六篇](../part6/index.md)；评估方法、故障分类、安全威胁与生产治理原则见[第七篇](../part7/index.md)；跨章接口映射、部署架构档位模板与安全治理清单分别集中维护于[附录C](../appendix_c_schemas.md)、[附录D](../appendix_d_deployment.md)与[附录F](../appendix_f_security.md)。
