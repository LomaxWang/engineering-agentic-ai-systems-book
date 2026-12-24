# 配套资源说明

全书的代码、合成数据、实验配置、执行记录和可编辑图表可用于复查书稿中的设计和结果。阅读正文不依赖本地运行实验。复现实验时先固定检出的仓库版本，再核对依赖、输入、身份与权限假设、指标分母和输出范围。模型服务的单次调用不能证明模型总体能力，固定响应及逻辑时钟不能证明真实网络或生产环境表现。

第36—39章的[复现环境](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/README.md)、[研究记录](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/STUDIES.md)、[测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch37/README.md)、[回归与故障注入](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch38/regression_report.md)、[部署演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch39/release_report.md)共同说明工程验证路径。第34章的三个综合项目入口为 [PRJ-1](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/projects/PRJ-1/README.md)、[PRJ-2](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/projects/PRJ-2/README.md) 和 [PRJ-3](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/projects/PRJ-3/README.md)。多章共用的合成语料、检索代码与交接接口见[政策助手共享资源](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/policy_assistant/README.md)。

## 按章节查找

| 对应章节 | 配套材料 |
| --- | --- |
| 第1章 | [任务理解与分类样例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch01/) |
| 第2章 | [单轮输出与行动闭环回放](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch02/) |
| 第3章 | [架构、对象模式与最小循环](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch03/) |
| 第4章 | [架构决策记录与生命周期门禁](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch04/) |
| 第5—8章 | [提示、上下文、路由与推理实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/) |
| 第9章 | [规划任务、结构与校验器](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch09/) |
| 第10章 | [计划修订与对照实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch10/) |
| 第11章 | [工具注册、发现与选择实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch11/) |
| 第12章 | [行动执行、幂等与副作用边界](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch12/) |
| 第13章 | [轨迹、验收与恢复演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch13/) |
| 第14章 | [状态、工作记忆和表示实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch14/) |
| 第15章 | [记忆实现及身份、作用域和删除测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch15/) |
| 第16章 | [检索实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch16/)与[共享检索语料](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/policy_assistant/) |
| 第17章 | [适应、反思与更新接受实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch17/) |
| 第18—21章 | [第18章角色契约](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/docs/zh/part5/ch18_multi_agent_roles.md)、[第36章研究入口](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/STUDIES.md)与[固定实验夹具](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/fixtures/study/) |
| 第22章 | [异步运行时](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch22/) |
| 第23章 | [会话状态机与事件回放](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch23/) |
| 第24章 | [流式打断实验和运行说明](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch24/) |
| 第25章 | [多模态协同与降级用例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch25/) |
| 第26章 | [评估协议、指标字典与基准卡](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch26/) |
| 第27章 | [容量模型、负载配置与剖析报告](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch27/) |
| 第28—30章 | [故障、威胁与生产治理模拟](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/) |
| 第31章 | [研究与软件补丁接受实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch31/) |
| 第32章 | [领域场景和边界示例](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch32/) |
| 第33章 | [企业采用演练](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch33/) |
| 第34章 | [项目对照](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch34/)及[三个综合项目入口](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/projects/) |
| 第35章 | [研究问题与证据成熟度材料](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch35/) |
| 第36章 | [参考实现和可复现实验](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/) |
| 第37章 | [行为、集成和回归测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch37/) |
| 第38章 | [回归夹具与故障注入报告](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch38/) |
| 第39章 | [部署演练、交付验收与回滚记录](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch39/) |
| 附录G | [最小教学复现及测试](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/appendix_g/) |
| 图表 | [第14—17、33—35章的源文件和登记表](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/scripts/figures/README.md) |

第5—8章、第28—30章共享一个研究资源入口。各章目录保留本章说明和数据；统一实验说明、运行边界与已保存记录见 [model_studies](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/model_studies/README.md)。第18—21章的角色和实验材料纳入第36章共享研究包，故没有另设重复目录。

软件、原创教学数据和引用的外部资料分别依照其来源及许可使用。书稿中的引用或登记不意味着可再版第三方图表、数据或全文。
