# 附录 H：参考文献与延伸阅读

本附录按工程问题组织阅读入口。专题表列出原始资料、阅读问题和采用该资料的章末书目。不同章节采用不同版本时，可沿回链查看具体版本与引用范围。H.1—H.6 所列资料的版本和访问日期以章末条目为准。

## H.1 状态、记忆与跨会话能力

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-M01 | Sumers 等，2023，[CoALA](https://arxiv.org/abs/2309.02427) | 记忆、行动与决策怎样组织为架构？哪些对象只是分类框架？ | [第14章](part4/ch14_state_working_memory_context.md#ref-14-2)、[第15章](part4/ch15_long_term_memory.md#ref-15-6) |
| H-M02 | Park 等，2023，[Generative Agents](https://arxiv.org/abs/2304.03442) | 经验、反思与相关性检索怎样影响模拟行为？评估与企业任务有什么差别？ | [第14章](part4/ch14_state_working_memory_context.md#ref-14-10)、[第15章](part4/ch15_long_term_memory.md#ref-15-1) |
| H-M03 | Packer 等，2023，[MemGPT](https://arxiv.org/abs/2310.08560) | 记忆层之间怎样移动内容？“存得下”与“用得对”怎样区分？ | [第14章](part4/ch14_state_working_memory_context.md#ref-14-3)、[第15章](part4/ch15_long_term_memory.md#ref-15-2) |
| H-M04 | Zhong 等，2023，[MemoryBank](https://arxiv.org/abs/2305.10250) | 个性化信息怎样形成与保留？偏好变化如何评价？ | [第15章](part4/ch15_long_term_memory.md#ref-15-3) |
| H-M05 | Liu 等，2024 年期刊版（2023 年预印本），[Lost in the Middle](https://arxiv.org/abs/2307.03172) | 上下文位置怎样改变证据利用？长输入为何不等于稳定利用？ | [第2章](part1/ch02_from_llms_to_agents.md#ref-2-4)、[第6章](part2/ch06_context_structured_outputs.md#ref-6-2)、[第14章](part4/ch14_state_working_memory_context.md#ref-14-4)、[第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-8) |
| H-M06 | Maharana 等，2024，[LoCoMo](https://arxiv.org/abs/2402.17753) | 跨会话记忆的任务与标注怎样组织？ | [第15章](part4/ch15_long_term_memory.md#ref-15-4)、[第35章](part8/ch35_open_problems.md#ref-35-8) |
| H-M07 | Wu 等，2024，[LongMemEval](https://arxiv.org/abs/2410.10813) | 信息更新、时间与拒答怎样成为长期记忆评价的一部分？ | [第15章](part4/ch15_long_term_memory.md#ref-15-5)、[第35章](part8/ch35_open_problems.md#ref-35-9) |

建议先运行本书的结构化记忆选择，再阅读开放对话评测。前者隔离身份、时效和删除规则，后者增加抽取、时间推理和生成。比较结果时先统一任务分母与判定方式。

## H.2 知识检索与证据

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-K01 | Robertson、Zaragoza，2009，[BM25 and Beyond](https://doi.org/10.1561/1500000019) | 词频饱和与长度归一化有什么作用？中文词项方案怎样影响匹配？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-9) |
| H-K02 | Karpukhin 等，2020，[DPR](https://arxiv.org/abs/2004.04906) | 双编码器怎样训练、检索与评价？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-5) |
| H-K03 | Lewis 等，2020，[RAG](https://arxiv.org/abs/2005.11401) | 检索与生成如何结合？回答正确与证据支持是否同一指标？ | [第6章](part2/ch06_context_structured_outputs.md#ref-6-9)、[第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-7) |
| H-K04 | Khattab、Zaharia，2020，[ColBERT](https://arxiv.org/abs/2004.12832) | 晚交互如何权衡表示能力和检索效率？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-6) |
| H-K05 | Asai 等，2024 年会议版（2023 年预印本），[Self-RAG](https://arxiv.org/abs/2310.11511) | 检索、生成与批评如何联合学习？与简单循环有什么区别？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-1) |
| H-K06 | Yan 等，2024，[Corrective RAG](https://arxiv.org/abs/2401.15884) | 检索质量判断如何影响后续取证？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-10) |
| H-K07 | Edge 等，2024，[GraphRAG](https://arxiv.org/abs/2404.16130) | 全局总结与局部事实查找有什么差别？图构建增加哪些证据责任？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-4) |
| H-K08 | BAAI，[BGE 中文模型卡](https://huggingface.co/BAAI/bge-small-zh-v1.5) | 查询/片段编码接口、向量使用和模型版本怎样固定？ | [第16章](part4/ch16_retrieval_knowledge_agents.md#ref-16-2) |

阅读检索论文时分开看候选召回、排序、最终生成和计算成本。权限过滤、制度生效与组织发布属于额外工程约束，不能从开放域问答成绩直接推定已经满足。

## H.3 反馈、经验与持续学习

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-L01 | Madaan 等，2023，[Self-Refine](https://arxiv.org/abs/2303.17651) | 自反馈怎样产生候选修订？收益依赖哪些任务与停止条件？ | [第17章](part4/ch17_reflection_adaptation.md#ref-17-1) |
| H-L02 | Shinn 等，2023，[Reflexion](https://arxiv.org/abs/2303.11366) | 语言反馈如何作为经验影响后续尝试？ | [第10章](part3/ch10_iterative_reasoning_revision.md#ref-10-4)、[第17章](part4/ch17_reflection_adaptation.md#ref-17-2) |
| H-L03 | Huang 等，2023，[自纠错局限](https://arxiv.org/abs/2310.01798) | 没有外部反馈时，推理修订为什么可能退化？ | [第17章](part4/ch17_reflection_adaptation.md#ref-17-3) |
| H-L04 | Kirkpatrick 等，2017，[EWC，PNAS 期刊版](https://doi.org/10.1073/pnas.1611835114)（预印本初版 2016） | 参数持续学习怎样保留旧任务？与应用记忆有何区别？ | [第17章](part4/ch17_reflection_adaptation.md#ref-17-4)、[第35章](part8/ch35_open_problems.md#ref-35-5) |
| H-L05 | Wang 等，2023，[Voyager](https://arxiv.org/abs/2305.16291) | 课程、技能库与反馈怎样组合？Minecraft 证据如何约束迁移主张？ | [第35章](part8/ch35_open_problems.md#ref-35-4) |

把有效研究与负面研究成对阅读：先查反馈来源、候选选择和预算，再比较效果。参数不变的经验积累可以改善行为，但不应称为每次交互都在训练模型。

## H.4 交互环境、评估与迁移

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-E01 | Liu 等，2024 年会议版（2023 年预印本），[AgentBench](https://arxiv.org/abs/2308.03688) | 多环境任务、行动与失败类型 | [第26章](part7/ch26_evaluation_methods.md#ref-26-6)、[第35章](part8/ch35_open_problems.md#ref-35-1) |
| H-E02 | Zhou 等，2024 年会议版（2023 年预印本），[WebArena](https://arxiv.org/abs/2307.13854) | 网页状态、动作空间、任务验收 | [第13章](part3/ch13_action_traces_recovery.md#ref-13-6)、[第21章](part5/ch21_perception_environment.md#ref-21-3)、[第26章](part7/ch26_evaluation_methods.md#ref-26-11)、[第35章](part8/ch35_open_problems.md#ref-35-7) |
| H-E03 | Jimenez 等，2024 年会议版（2023 年预印本），[SWE-bench](https://arxiv.org/abs/2310.06770) | 真实问题、代码修改、测试判定与数据划分 | [第26章](part7/ch26_evaluation_methods.md#ref-26-3)、[第31章](part8/ch31_software_knowledge_work.md#ref-31-1)、[第35章](part8/ch35_open_problems.md#ref-35-2) |
| H-E04 | Xie 等，2024，[OSWorld](https://arxiv.org/abs/2404.07972) | 桌面观测、跨应用操作与执行评估 | [第21章](part5/ch21_perception_environment.md#ref-21-4)、[第35章](part8/ch35_open_problems.md#ref-35-3) |
| H-E05 | Open X-Embodiment Collaboration，2023，[OXE/RT-X](https://arxiv.org/abs/2310.08864) | 跨机器人数据、正迁移及目标平台条件 | [第35章](part8/ch35_open_problems.md#ref-35-6) |

上述论文会持续修订，榜单和模型能力也会变化。本书引用其问题设置与机制，未把论文首次发布时的得分写成当前模型排名。使用数据时另查所用版本与许可。

## H.5 身份、来源、采用与工程规范

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-G01 | IETF，2025，[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) | OAuth 授权安全实践 | [第11章](part3/ch11_tool_discovery_calling.md#ref-11-9)、[第33章](part8/ch33_enterprise_adoption.md#ref-33-2) |
| H-G02 | IETF，2013，[RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html) | 令牌撤销 | [第33章](part8/ch33_enterprise_adoption.md#ref-33-3) |
| H-G03 | IETF，2015，[RFC 7662](https://www.rfc-editor.org/rfc/rfc7662.html) | 令牌状态查询 | [第33章](part8/ch33_enterprise_adoption.md#ref-33-4) |
| H-G04 | W3C，2013，[PROV-DM](https://www.w3.org/TR/prov-dm/) | 实体、活动、参与者及来源关系 | [第13章](part3/ch13_action_traces_recovery.md#ref-13-2)、[第33章](part8/ch33_enterprise_adoption.md#ref-33-5) |
| H-G05 | SQLite，[事务文档](https://www.sqlite.org/lang_transaction.html) | 本地事务的范围与限制 | [第12章](part3/ch12_action_execution.md#ref-12-10)、[第34章](part8/ch34_capstone_reference_architectures.md#ref-34-1)、[第37章](part9/ch37_agent_testing.md#ref-37-3) |
| H-G06 | Brynjolfsson、Li、Raymond，[Generative AI at Work](https://www.nber.org/papers/w31161) | 工作场景与效果异质性，不移植收益率 | [第33章](part8/ch33_enterprise_adoption.md#ref-33-1) |
| H-G07 | OWASP，2025，[LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | 外部内容与指令来源区分 | [第14章](part4/ch14_state_working_memory_context.md#ref-14-9)、[第15章](part4/ch15_long_term_memory.md#ref-15-7) |
| H-G08 | OWASP，2026，[LLM01: Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) | 核查哪些输入属于不可信内容，以及如何验证指令与数据的隔离。 | [第29章](part7/ch29_security_safety_alignment.md#ref-29-5) |
| H-G09 | NIST，2023，[AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | 风险管理的职责和证据如何对应设计、测量与处置？ | [第1章](part1/ch01_agentic_ai_overview.md#ref-1-3)、[第4章](part1/ch04_system_lifecycle_design.md#ref-4-9)、[第26章](part7/ch26_evaluation_methods.md#ref-26-7)、[第29章](part7/ch29_security_safety_alignment.md#ref-29-3)、[第30章](part7/ch30_production_governance.md#ref-30-4)、[第32章](part8/ch32_education_healthcare_finance.md#ref-32-3) |
| H-G10 | NIST，2024，[生成式人工智能风险管理配置文件](https://doi.org/10.6028/NIST.AI.600-1) | 生成式人工智能的风险怎样进入评估与上线治理？ | [第26章](part7/ch26_evaluation_methods.md#ref-26-2)、[第29章](part7/ch29_security_safety_alignment.md#ref-29-4) |
| H-G11 | Beyer 等编，2016，[Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) | 怎样确定服务目标和错误预算，并据此设计发布门禁与故障演练？ | [第4章](part1/ch04_system_lifecycle_design.md#ref-4-3)、[第30章](part7/ch30_production_governance.md#ref-30-1)、[第30章](part7/ch30_production_governance.md#ref-30-2)、[第38章](part9/ch38_regression_fault_injection.md#ref-38-6)、[第39章](part9/ch39_deployment_continuous_delivery.md#ref-39-5) |
| H-G12 | 欧盟，2024，[《人工智能法案》](https://eur-lex.europa.eu/eli/reg/2024/1689) | 哪些义务取决于提供者或部署者身份、用途与系统风险分类？ | [第30章](part7/ch30_production_governance.md#ref-30-6) |
| H-G13 | SLSA，[制品来源规范 v1.2](https://slsa.dev/spec/v1.2/provenance) | 如何把制品与构建记录绑定，并在发布演练中验证该关系？ | [第36章](part9/ch36_reference_implementation.md#ref-36-3)、[第39章](part9/ch39_deployment_continuous_delivery.md#ref-39-6) |

规范给出接口与机制，业务组织仍需定义批准、责任、数据用途与申诉。将规范名称写进架构图不等于已经完成相应集成，应保留实际配置与测试证据。

## H.6 架构、推理、工具与运行时的基础导航

| 阅读 ID | 原始资料 | 阅读问题或用途 | 章末书目 |
| --- | --- | --- | --- |
| H-F01 | Wei 等，2022，[Chain-of-Thought](https://arxiv.org/abs/2201.11903) | 推理提示的效果依赖什么任务与规模？推理文字与可核验行动有什么差别？ | [第8章](part2/ch08_foundation_model_reasoning.md#ref-8-7) |
| H-F02 | Yao 等，2023 年会议版（2022 年预印本），[ReAct](https://arxiv.org/abs/2210.03629) | 推理与行动如何交替？观测如何改变下一步？ | [第1章](part1/ch01_agentic_ai_overview.md#ref-1-7)、[第8章](part2/ch08_foundation_model_reasoning.md#ref-8-3)、[第9章](part3/ch09_task_decomposition_planning.md#ref-9-8)、[第10章](part3/ch10_iterative_reasoning_revision.md#ref-10-3)、[第11章](part3/ch11_tool_discovery_calling.md#ref-11-2) |
| H-F03 | Schick 等，2023，[Toolformer](https://arxiv.org/abs/2302.04761) | 模型怎样学习调用工具？训练机制与运行时授权怎样分开？ | [第11章](part3/ch11_tool_discovery_calling.md#ref-11-1) |
| H-F04 | Wallace 等，2024，[The Instruction Hierarchy](https://arxiv.org/abs/2404.13208) | 怎样界定消息的指令优先级？模型遵循指令与运行时的业务授权各需怎样验证？ | [第5章](part2/ch05_prompt_instruction_hierarchies.md#ref-5-6)、[第29章](part7/ch29_security_safety_alignment.md#ref-29-8) |
| H-F05 | CNCF，[CloudEvents 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) | 事件身份、来源与类型怎样标准化？标准信封不提供哪些业务保证？ | [第3章](part1/ch03_agent_architecture.md#ref-3-2)、[第19章](part5/ch19_multi_agent_communication.md#ref-19-4)、[第23章](part6/ch23_sessions_events_state.md#ref-23-6) |
| H-F06 | Smith，1980，[Contract Net Protocol](https://doi.org/10.1109/TC.1980.1675516) | 任务公告、投标和分派分别由谁完成？协调协议还需要哪些业务验收条件？ | [第18章](part5/ch18_multi_agent_roles.md#ref-18-3) |
| H-F07 | Little，1961，[排队公式 L = λW](https://doi.org/10.1287/opre.9.3.383) | 稳态下的平均在途任务数、到达率与停留时间如何关联？ | [第22章](part6/ch22_orchestration_runtime.md#ref-22-3) |
| H-F08 | W3C，[Trace Context](https://www.w3.org/TR/trace-context/) | 一次请求跨越多个组件时，如何关联追踪记录并复核失败路径？ | [第38章](part9/ch38_regression_fault_injection.md#ref-38-8) |

基础导航用于定位问题与原始资料；逐章的正式书目见[全书参考文献索引](reference_index.md)。标准事件格式有助于互操作，租约、幂等、取消与业务验收仍由系统协议定义。[第34章](part8/ch34_capstone_reference_architectures.md)比较三种架构的责任边界。[第九篇](part9/index.md)采用独立实现，分别检验本地写入、响应丢失和重试后的业务状态。

## H.7 资料登记样例与索引入口

完整条目样例：`H-L02`，题名 *Reflexion: Language Agents with Verbal Reinforcement Learning*，Shinn 等，2023，原始标识 `arXiv:2303.11366`，核验日期 2026-11-09；用于 Ch17 的语言反馈与经验机制；不作为本书脚本修复率的来源。登记将书目存在、内容支持与本地实验三个证据层分开。

补充导航：[主题索引](topic_index.md)、[人名与机构索引](name_index.md)、[版本与补充材料](afterword.md)。全书39章的正式书目已按章汇总于[全书参考文献索引](reference_index.md)，下列九篇阅读地图用于选择入口。索引由正文生成，不代表所有外部网址已重新访问或每项引用均已完成内容复核。


## H.8 九篇阅读地图

先从篇导读查看章节关系与阅读路线，再到[全书参考文献索引](reference_index.md)按章查阅具体来源。

| 篇导读 | 重点检查的问题 |
| --- | --- |
| [第一篇：智能体人工智能系统基础](part1/index.md) | 先区分模型生成、行动执行与业务验收，再确定自主权和人类责任。 |
| [第二篇：模型交互与推理基础](part2/index.md) | 检查指令来源、结构校验和能力契约；提示约束不能替代执行授权。 |
| [第三篇：智能体核心能力](part3/index.md) | 沿任务分解、工具选择、外部作用和恢复链路阅读，区分建议与已经执行的动作。 |
| [第四篇：记忆、知识与智能体学习](part4/index.md) | 分开分析状态正确性、长期记录有效性与检索证据支持，参照 H.1—H.3。 |
| [第五篇：多智能体与环境交互系统](part5/index.md) | 先读角色与消息边界，再检查协商失败、感知延迟和外部事实确认。 |
| [第六篇：运行时工程与交互基础设施](part6/index.md) | 比较编排、事件、打断和多模态的时序约束，注意局部模式版本并不相同。 |
| [第七篇：评估、可信性与生产治理](part7/index.md) | 从任务判定和分母出发，再看容量、可靠性、安全和发布责任；平均分不能替代风险切片。 |
| [第八篇：应用、综合项目与未来方向](part8/index.md) | 比较场景所需的独立验收和专业责任，使用 H.4—H.5 的研究与规范入口。 |
| [第九篇：工程实践、可运行代码与测试](part9/index.md) | 逐项检查实际输入、断言、失败注入与发布记录，区分本地模拟和生产验证。 |
