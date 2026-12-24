# 智能体人工智能系统工程手册：从大语言模型到生产级智能体

把一项任务交给智能体，意味着把一部分原本由人或程序预先作出的决定留到执行时。智能体可以根据新证据调整计划，也可能在依据已经失效时继续行动。本书沿着一项任务从提出到完成的过程，讨论怎样分配决策权、约束外部操作，并检验系统究竟取得了什么结果。

## 全书架构

![《智能体人工智能系统工程手册》全书架构图，展示从智能体基础、模型交互、规划行动、记忆知识、多智能体协作、运行时，到评估治理、应用项目和可运行工程实践的九篇结构及其依赖关系](../images/Yu-FrontMatter-Fig01-ZH.svg)

*图 FM-1　从模型交互到生产运行，测试和运行结果为下一轮设计提供依据。*

## 全书目录概览

全书分九篇、39章，另有8个附录。前三篇讨论系统怎样选择并执行行动，第四至第六篇考察信息、协作和运行时如何影响这些行动，最后三篇将系统置于评估、行业应用与工程实践中检验。

[序言](preface.md) · [缩略语与符号表](abbreviations.md) · [作者与贡献者](authors.md) · [图表目录](figures_tables.md)

- [第一篇：智能体人工智能系统基础](part1/index.md) · 第1—4章
- [第二篇：模型交互与推理基础](part2/index.md) · 第5—8章
- [第三篇：智能体核心能力](part3/index.md) · 第9—13章
- [第四篇：记忆、知识与智能体学习](part4/index.md) · 第14—17章
- [第五篇：多智能体与环境交互系统](part5/index.md) · 第18—21章
- [第六篇：运行时工程与交互基础设施](part6/index.md) · 第22—25章
- [第七篇：评估、可信性与生产治理](part7/index.md) · 第26—30章
- [第八篇：应用、综合项目与未来方向](part8/index.md) · 第31—35章
- [第九篇：工程实践、可运行代码与测试](part9/index.md) · 第36—39章

## 分篇目录

### 第一篇：智能体人工智能系统基础

从目标、状态、行动与反馈出发，区分模型能力和系统权限。任务的哪些决定值得交给智能体，决定了架构与生命周期中的控制方式。

- [本篇导读](part1/index.md)
- [第1章 智能体人工智能概论](part1/ch01_agentic_ai_overview.md)
- [第2章 从大语言模型到智能体](part1/ch02_from_llms_to_agents.md)
- [第3章 智能体架构基础](part1/ch03_agent_architecture.md)
- [第4章 智能体系统生命周期与设计原则](part1/ch04_system_lifecycle_design.md)

### 第二篇：模型交互与推理基础

同一段文字可能是用户指令，也可能是检索到的资料。本篇讨论怎样识别信息来源、组织上下文，并在成本与时延约束下选择模型和推理方法。

- [本篇导读](part2/index.md)
- [第5章 提示与指令层级](part2/ch05_prompt_instruction_hierarchies.md)
- [第6章 上下文工程与结构化输出](part2/ch06_context_structured_outputs.md)
- [第7章 模型选择、路由与能力契约](part2/ch07_model_routing_contracts.md)
- [第8章 基础模型推理](part2/ch08_foundation_model_reasoning.md)

### 第三篇：智能体核心能力

计划中的一步如何成为外部系统中的一次操作？本篇沿着任务分解、计划修订、工具选择与执行的顺序，讨论如何核实结果，以及何时可以重试。

- [本篇导读](part3/index.md)
- [第9章 任务分解与规划](part3/ch09_task_decomposition_planning.md)
- [第10章 迭代推理与计划修订](part3/ch10_iterative_reasoning_revision.md)
- [第11章 工具发现、选择与调用](part3/ch11_tool_discovery_calling.md)
- [第12章 行动执行与外部操作](part3/ch12_action_execution.md)
- [第13章 行动轨迹、验证与恢复](part3/ch13_action_traces_recovery.md)

### 第四篇：记忆、知识与智能体学习

一条过去有效的经验，可能在政策更新后失效。本篇比较工作记忆、长期记忆与外部知识的更新方式，考察检索和反思如何影响后续判断。

- [本篇导读](part4/index.md)
- [第14章 智能体状态、工作记忆与上下文管理](part4/ch14_state_working_memory_context.md)
- [第15章 长期记忆与个性化](part4/ch15_long_term_memory.md)
- [第16章 检索增强与知识驱动智能体](part4/ch16_retrieval_knowledge_agents.md)
- [第17章 反思、自我纠错与持续适应](part4/ch17_reflection_adaptation.md)

### 第五篇：多智能体与环境交互系统

增加参与者既可能带来新的信息，也可能重复同一个错误。本篇从角色、通信与集体推理入手，分析多个智能体如何形成判断，并根据环境反馈调整行动。

- [本篇导读](part5/index.md)
- [第18章 多智能体角色与组织结构](part5/ch18_multi_agent_roles.md)
- [第19章 多智能体通信与协调](part5/ch19_multi_agent_communication.md)
- [第20章 集体推理、辩论与协商](part5/ch20_collective_reasoning.md)
- [第21章 智能体感知与环境交互](part5/ch21_perception_environment.md)

### 第六篇：运行时工程与交互基础设施

用户已经打断对话，先前发出的请求却可能仍在执行。本篇讨论编排、会话状态、流量控制与多模态时序，说明如何辨认仍然有效的结果。

- [本篇导读](part6/index.md)
- [第22章 智能体编排与执行运行时](part6/ch22_orchestration_runtime.md)
- [第23章 会话、事件与状态机](part6/ch23_sessions_events_state.md)
- [第24章 流式流水线、流量控制与用户打断](part6/ch24_streaming_interrupts.md)
- [第25章 多模态交互与实时协调](part6/ch25_multimodal_realtime.md)

### 第七篇：评估、可信性与生产治理

一次更新缩短了响应时间，却也可能拒绝了更多复杂任务。本篇把任务质量、负载与故障恢复放在相同的评价条件下考察，进而讨论安全边界和上线决策。

- [本篇导读](part7/index.md)
- [第26章 智能体评估方法](part7/ch26_evaluation_methods.md)
- [第27章 基准测试、性能分析与容量规划](part7/ch27_benchmarking_capacity.md)
- [第28章 可靠性与故障工程](part7/ch28_reliability_failure.md)
- [第29章 安全、系统安全与对齐](part7/ch29_security_safety_alignment.md)
- [第30章 生产部署、监控与治理](part7/ch30_production_governance.md)

### 第八篇：应用、综合项目与未来方向

从软件开发、知识工作到教育、医疗和金融，专业规范改变了可接受的错误与必须保留的证据。三个综合项目进一步比较不同架构的适用条件。

- [本篇导读](part8/index.md)
- [第31章 软件工程与知识工作中的智能体人工智能](part8/ch31_software_knowledge_work.md)
- [第32章 教育、医疗与金融中的智能体人工智能](part8/ch32_education_healthcare_finance.md)
- [第33章 企业智能体系统与实践采用](part8/ch33_enterprise_adoption.md)
- [第34章 综合项目与参考架构](part8/ch34_capstone_reference_architectures.md)
- [第35章 开放问题与未来方向](part8/ch35_open_problems.md)

### 第九篇：工程实践、可运行代码与测试

从固定环境和输入开始，逐步建立单元测试、集成测试与端到端验证。通过故障注入、评估回归和部署演练，检查系统在变更后能否保持原有承诺。

- [本篇导读](part9/index.md)
- [第36章 参考实现架构、配置与可复现环境](part9/ch36_reference_implementation.md)
- [第37章 智能体单元测试、集成测试与端到端测试](part9/ch37_agent_testing.md)
- [第38章 评估回归、故障注入与可观测测试](part9/ch38_regression_fault_injection.md)
- [第39章 部署演练、持续交付与工程综合实践](part9/ch39_deployment_continuous_delivery.md)

## 附录

- [附录A：术语与缩略语](appendix_a_terms.md)
- [附录B：智能体评估指标与测量方法](appendix_b_metrics.md)
- [附录C：接口、模式与事件轨迹](appendix_c_schemas.md)
- [附录D：部署档位与验收模板](appendix_d_deployment.md)
- [附录E：模型、工具、提示与知识配置记录](appendix_e_config.md)
- [附录F：安全、隐私与治理清单](appendix_f_security.md)
- [附录G：故障诊断与恢复手册](appendix_g_failures.md)
- [附录H：参考文献与延伸阅读](appendix_h_reading.md)

## 索引与配套资源

[全书参考文献索引](reference_index.md) · [主题索引](topic_index.md) · [人名与机构索引](name_index.md) · [配套资源说明](asset_contract.md) · [后记与版本说明](afterword.md)
