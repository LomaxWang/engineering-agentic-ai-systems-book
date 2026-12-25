# 政策检索与综合项目的共享实现

[第16章](../../docs/zh/part4/ch16_retrieval_knowledge_agents.md)的检索实验和[第34章](../../docs/zh/part8/ch34_capstone_reference_architectures.md)的架构对照使用同一组合成政策。数据包括 50 份政策、40 个检索问题与 60 项综合任务。检索结果按部门、版本与生效日期过滤。模拟的身份和批准记录只适用于本地试验。

- [数据说明](data_card.json)与[政策原文](data/policies/)记录输入及版本。[生成脚本](build_data.py)会重写本地样本。
- [检索实现](retrieval.py)提供词法检索与证据匹配，[第16章实验](../ch16/)比较检索方法。
- [项目实现](projects.py)管理 SQLite 状态，[第34章实验](../ch34/)比较三种架构。[单项入口](../ch34/run_task.py)支持分别运行。
- [接口说明](interface_register.md)与[交接模式](message_schema.json)定义跨角色传递的字段及约束。

在仓库根目录执行 `uv run --extra test pytest tests/test_memory_and_projects.py` 可检查记忆隔离、检索权限和项目交接。

`references.bib`、`literature_registry.json` 和 `standards_registry.json` 保留来源及核对记录，包括未能访问的条目。出版引用以[书稿参考文献索引](../../docs/zh/reference_index.md)为准。
