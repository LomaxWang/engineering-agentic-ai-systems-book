# 配套资源说明

本书的配套资源用于检查方法与实现边界，包括示例程序、教学数据、配置、模式、可编辑图表、测试及运行记录。九篇正文提供问题与机制的解释，第34章组织三个综合项目，第36—39章说明复现、测试、回归和发布演练。

前八篇在正文中给出可独立阅读的方法、案例及结果。第九篇集中说明可运行代码的使用方式。

使用资源时，先记录实际检出的仓库提交，再核对对应章节的环境、输入、权限和证据范围。固定响应和逻辑时钟适合隔离协议问题，不代表真实模型质量或真实网络性能；真实服务扩展需要重新完成相应验收。

- [配置与运行记录](appendix_e_config.md)：关联模型、工具、提示、知识和结果。
- [接口与模式](appendix_c_schemas.md)：区分语义对应和局部模式，明确不兼容的身份或版本。
- [安全与治理清单](appendix_f_security.md)：记录实际检查条件和未验证项目。
- [图表目录](figures_tables.md)与[全书参考文献索引](reference_index.md)：返回正文和来源。
- [版本与勘误](afterword.md)：说明固定版本引用、许可和后续修订。

## 三套实现的区别

- 第9—13章的[行动执行与独立验收](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/action_pipeline)。将五章的模块连接起来，检查写入结果与工具返回值是否一致。
- 第34章的[架构对照](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch34)。三种架构共用 50 份政策和 60 项申请，比较交接与恢复行为。
- 第36—39章的[运行验证](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36)。另用小型夹具检验提交后中断、测试与回滚。项目编号沿用第34章，结果须分别统计。

## 按章节查找

第5—8章和第28—30章的[实验档案](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/studies)区分了模型响应与本地模拟。第18章用独立的离散事件模型比较组织结构。第19—21章的实验共用第36章的[运行环境](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/STUDIES.md)。

| 书稿 | 配套材料 |
| --- | --- |
| [第1章](part1/ch01_agentic_ai_overview.md) | [退款需求卡与 12 个分类样例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch01) |
| [第2章](part1/ch02_from_llms_to_agents.md) | [20 项任务、失效目录和三路离线回放](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch02) |
| [第3章](part1/ch03_agent_architecture.md) | [局部对象模式、最小循环和十项契约回放](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch03) |
| [第4章](part1/ch04_system_lifecycle_design.md) | [采购草稿的设计决策与生命周期门禁](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch04) |
| [第5章](part2/ch05_prompt_instruction_hierarchies.md) | [提示包与退款审阅样本](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch05) |
| [第6章](part2/ch06_context_structured_outputs.md) | [上下文清单与输出校验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch06) |
| [第7章](part2/ch07_model_routing_contracts.md) | [路由任务与成本核算](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch07) |
| [第8章](part2/ch08_foundation_model_reasoning.md) | [推理策略与候选验证](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch08) |
| [第9章](part3/ch09_task_decomposition_planning.md) | [规划任务、结构与校验器](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch09/) |
| [第10章](part3/ch10_iterative_reasoning_revision.md) | [计划修订与对照实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch10/) |
| [第11章](part3/ch11_tool_discovery_calling.md) | [工具注册、发现与选择实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch11/) |
| [第12章](part3/ch12_action_execution.md) | [行动执行、幂等与副作用边界](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch12/) |
| [第13章](part3/ch13_action_traces_recovery.md) | [轨迹、验收与恢复演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch13/) |
| [第14章](part4/ch14_state_working_memory_context.md) | [状态、工作记忆和表示实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch14/) |
| [第15章](part4/ch15_long_term_memory.md) | [记忆实现及身份、作用域和删除测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch15/) |
| [第16章](part4/ch16_retrieval_knowledge_agents.md) | [检索实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch16/)与[共享检索语料](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/policy_assistant/) |
| [第17章](part4/ch17_reflection_adaptation.md) | [适应、反思与更新接受实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch17/) |
| [第18章](part5/ch18_multi_agent_roles.md) | [组织调度与故障注入](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch18/)、[研究、执行与核验角色的权限及退出条件](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/fixtures/study/role_contracts.json) |
| [第19章](part5/ch19_multi_agent_communication.md) | [协议故障与交接记录](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch19) |
| [第20章](part5/ch20_collective_reasoning.md) | [投票与证据审查的逐轮记录](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch20) |
| [第21章](part5/ch21_perception_environment.md) | [表单与网格环境中的观察和行动](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch21) |
| [第22章](part6/ch22_orchestration_runtime.md) | [异步运行时](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch22/) |
| [第23章](part6/ch23_sessions_events_state.md) | [会话状态机与事件回放](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch23/) |
| [第24章](part6/ch24_streaming_interrupts.md) | [流式打断实验和运行说明](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch24/) |
| [第25章](part6/ch25_multimodal_realtime.md) | [多模态协同与降级用例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch25/) |
| [第26章](part7/ch26_evaluation_methods.md) | [合成轨迹评分与配对重抽样](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch26/)、[评估协议](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/evaluation_protocol.md)、[指标字典](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/metric_dictionary.yaml)、[基准卡](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/benchmark_card.md) |
| [第27章](part7/ch27_benchmarking_capacity.md) | [并发负载发生器与延迟报告](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch27/)、[容量模型](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/capacity_model.md)、[负载配置](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/load_profile.yaml)、[剖析报告](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/profiling_report.md) |
| [第28章](part7/ch28_reliability_failure.md) | [故障矩阵与事故复盘](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch28) |
| [第29章](part7/ch29_security_safety_alignment.md) | [威胁模型与安全验收](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch29) |
| [第30章](part7/ch30_production_governance.md) | [发布清单与治理职责](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch30) |
| [第31章](part8/ch31_software_knowledge_work.md) | [软件补丁验收与研究证据核对](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch31) |
| [第32章](part8/ch32_education_healthcare_finance.md) | [领域场景和边界示例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch32/) |
| [第33章](part8/ch33_enterprise_adoption.md) | [企业采用演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch33/) |
| [第34章](part8/ch34_capstone_reference_architectures.md) | [PRJ-1 至 PRJ-3 的单项运行和批量比较](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch34) |
| [第35章](part8/ch35_open_problems.md) | [研究问题与证据成熟度材料](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch35/) |
| [第36章](part9/ch36_reference_implementation.md) | [参考实现和可复现实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/) |
| [第37章](part9/ch37_agent_testing.md) | [行为、集成和回归测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch37/) |
| [第38章](part9/ch38_regression_fault_injection.md) | [回归夹具与故障注入报告](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch38/) |
| [第39章](part9/ch39_deployment_continuous_delivery.md) | [部署演练、交付验收与回滚记录](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch39/) |
| [附录 D](appendix_d_deployment.md) | [配置生命周期演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/deploy) |
| [附录 G](appendix_g_failures.md) | [24 项故障与恢复检查](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/appendix_g) |

第14—17章和第33—35章的中文图稿见[绘图脚本及登记表](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/scripts/figures/README.md)。

软件、原创材料与外部资料分别按各自声明使用。引用第三方资料不表示相关机构认可本书结论，也不自动取得再版其图表或数据的权利。
