# Part III: Core Agent Capabilities

An agent makes five related judgments between proposing an action and confirming the goal. A planner evaluates reachability within a model. New observations determine which dependencies require revalidation. Tool selection binds an abstract action to an implementation. The executor manages external effects, and a verifier assesses the goal against business evidence.

The information supporting these decisions changes over time. An approval may expire before dispatch. A committed write can leave a timeout in the client log. A successful call may fulfill only part of a goal. Policy queries and ticket submissions connect the five chapters through plan versions, invocation identities and acceptance evidence.

## Chapters

- [Chapter 9: Task Decomposition and Planning](ch09_task_decomposition_planning.md)
- [Chapter 10: Iterative Reasoning and Plan Revision](ch10_iterative_reasoning_revision.md)
- [Chapter 11: Tool Discovery, Selection, and Calling](ch11_tool_discovery_calling.md)
- [Chapter 12: Action Execution and External Operations](ch12_action_execution.md)
- [Chapter 13: Action Traces, Verification, and Recovery](ch13_action_traces_recovery.md)
