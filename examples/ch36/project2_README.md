# PRJ-2：协作、执行与独立核验

版本 `PRJ-2-local-1`，2026-11-20。统一案例为原创政策研究与模拟工单。运行只用 Python 标准库、SQLite，不调用真实模型或真实业务服务。原创代码和夹具采用根目录 MIT 许可。

## 系统边界

该本地实现把研究、执行和核验分成三个可执行角色，以消息、租约、根预算和独立业务读取衔接。它用于检查确定性接口与故障路径，不包含正式知识检索、分布式消息代理、真实身份认证或生产流量。

首项任务沿用 `T-DEMO-01`，其余七项检查设定的政策边界。本项目采用 `fixtures/study/` 中冻结的小型输入集；其覆盖范围与共享检索语料不同。

## 输入与唯一实现

| 内容 | 路径与规则 |
| --- | --- |
| 任务及答案 | `fixtures/study/project_tasks.json`、`project_expected.json`；答案只由最终外部评分读取 |
| 政策 | 原 `fixtures/policy.json`，`P20-A@2.0`；研究/执行复用原规则，核验另行检查 |
| 角色契约 | `fixtures/study/role_contracts.json`：权限、输入、输出、消费者、退出条件 |
| 消息 schema | `fixtures/study/message_schema.json` 唯一源；`coordination.validate_message` 校验此文件使用的有限词汇 |
| 运行清单 | `fixtures/study/study_manifest.json`；根 RPC 预算240，单工作最多3次领取、6刻度租约 |
| 任务板 | `src/book_reference/coordination.py:Board`：SQLite 事务保存任务、收件回执、事件和预算 |
| 角色驱动 | `project2.worker`：研究→执行→核验在各自 Python 子进程运行 |
| 业务核心 | 原 `engine.py`、`storage.py`、`contracts.py`、`adapters.py`；未复制新 Engine |
| 独立验收 | `project2.inspect_task` 以新只读连接检查服务/会话，与模型和执行者自报分开 |

`message_id` 绑定消息载荷，`job_id` 绑定阶段工作，`candidate_id` 绑定核验对象；`epoch` 隔离旧领取者，`task_id/revision` 绑定输入。业务操作仍用 `task_id:revision:create`，恢复不能为了重新获得授权而换键。同 ID 异载荷被拒绝。回执重放说明历史处理结果，不表示当前授权仍有效，需另查任务状态。

## 安装与运行

从仓库根目录执行，输出目录必须尚不存在；不需要模型账号或密钥：

```powershell
uv sync --project examples/ch36 --python 3.12 --locked
uv run --project examples/ch36 --python 3.12 --locked python examples/ch36/run_study.py project2 --output outputs/project2-first
uv run --python 3.12 pytest examples/ch37/tests/test_multi_agent_studies.py
```

最后输出 `{"passed": true, "command": "project2"}`，整体退出码0。若输出目录存在，退出2并保留原目录。其他入口说明见 [STUDIES.md](STUDIES.md)。首次安装 Python/依赖可能联网，运行期无网络。

## 执行和故障路径

研究进程领取工作、读取任务及政策，提交判断、条款引用与两份内容摘要。驱动器在当前候选上关闭研究工作，随后执行进程读取已关闭研究；摘要不匹配即拒绝。执行者调用原 Engine，只有符合政策且具备受信测试 grant 才能新建模拟工单。核验进程使用只读连接检查实际状态，不能审批或创建工单；最终负责者仍是 coordinator。

驱动按依赖顺序启动进程，并非并行 worker 池。首项执行者在业务服务提交后抛出已命名的故障，子进程以42退出，尚未提交阶段候选。驱动推进受控时钟至旧租约之后，再起执行进程；新代次隔离旧领取者，Engine 从持久会话查询原操作标识，得到已有工单，再提交执行结果。42是内部预期故障，不是容忍任意命令失败的通用约定。

数据、任务板与工具服务处于不同事务边界。该实例验证一个已声明的中断窗口，没有声称驱动器任意位置退出后都能自动续跑。需要恢复整个控制进程时，应扩展可恢复调度日志、待发通知和 deadline 策略，再增加中断测试，不能复制输出目录后擅自重置根预算。

## 输出、预期和验收

| 输出 | 用途与预期 |
| --- | --- |
| `report.json` | 8任务、24角色工作关闭、3工单；根权威 RPC 请求73/240；所有独立检查通过 |
| `events.json` | 领取、候选接受、关闭、角色和分配代次可关联 |
| `coordination.sqlite` | 持久任务板、收件回执和根预算；候选接受与事件同库原子更新 |
| `session.sqlite` | 原 Engine 的任务状态、稳定操作标识、尝试与事件 |
| `service.sqlite` | 独立业务工单与创建事件；3张工单、3个created |

`T-DEMO-01`、`P2-02`、`P2-08` 完成，其他任务因资格或待主管批准拒绝且无新作用。`P2-03/P2-04` 的拒绝不代表真实业务批准程序已经实现。最终核验既检查数量，也检查字段和批准摘要。

对根预算的73次计数单位是进入权威队列的 RPC 请求，包含提交、领取与候选关闭，不能改称73个网络数据包或token。业务服务另有原 Engine 的每任务两次尝试上限。真实模型调用、付费成本、端到端墙钟性能均未测量。

## 常见错误与定位

| 信号 | 定位与处理 |
| --- | --- |
| `asset_drift` | 对照 inventory 检查源码/输入差异；先审查、测试再显式seal，不能直接绕过 |
| `worker_role` / `worker_not_granted` | 检查阶段、可信进程身份、租约及任务终态 |
| `research_binding` | 研究后任务或政策已变；应按变更协议重做，不修改历史候选 |
| `verification_failed` | 独立读取实际工单和created事件，核对是否重复或字段/批准范围不符 |
| 根预算用尽、截止到达 | 停止自动接收，保留最后状态及负责人；不要清零计数继续执行 |

## 可检查的行为

从全新输出目录运行项目并检查 `report.json` 和 `events.json`。对于首项任务，单独查询业务数据库，确认提交后中断与恢复过程中只产生一个工单和一条创建事件。测试夹具还覆盖候选验收、过期租约、预算耗尽及旧代次输出。

若将持久消息队列接入此实现，应另外声明候选已接受后的通知丢失、旧代次回传与核验期限边界，并添加相应测试。异步交接自身不提供业务授权，也不保证跨数据库事务原子性。

## 与书稿的联系

第18章讨论角色契约，第19章讨论协调协议，第20章讨论集体判断，第21章讨论环境交互。第36、37章介绍参考实现及测试方法。
