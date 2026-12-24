# Part III: Core Agent Capabilities

A plan describes a possible route to a goal. Its feasibility depends on assumptions about the environment, available tools and resources. Each step tests some of those assumptions. When an assumption fails, the dependencies help the agent decide whether to replace a tool, reorder the remaining steps or reconsider the entire approach.

Chapters 9 and 10 examine how to construct and revise a plan. Chapters 11–13 follow an action from tool selection through execution to verification. They distinguish what a tool can do, what happened in the environment and whether the outcome satisfies the user’s goal.

## Chapters

- [Chapter 9: Task Decomposition and Planning](ch09_task_decomposition_planning.md)
- [Chapter 10: Iterative Reasoning and Plan Revision](ch10_iterative_reasoning_revision.md)
- [Chapter 11: Tool Discovery, Selection, and Calling](ch11_tool_discovery_calling.md)
- [Chapter 12: Action Execution and External Operations](ch12_action_execution.md)
- [Chapter 13: Action Traces, Verification, and Recovery](ch13_action_traces_recovery.md)

## Plan revision and execution history

Suppose an analysis selects a dataset version and computes two sets of statistics in parallel. If one tool becomes unavailable, the other result may remain useful. If the underlying dataset changes, both results need to be checked for comparability. The dependency graph tells the planner how far a revision must extend.

A revision can discard a step that has yet to start. Once the system has dispatched an operation, it must track its outcome even if the new plan no longer requires it.

## Decisions and evidence

| Stage | Basis for the decision | Result | Response to failure |
| --- | --- | --- | --- |
| Planning (Chapter 9) | Goal, constraints, available capabilities and state snapshot | Versioned task graph, static checks and acceptance criteria | Distinguish an invalid candidate from infeasibility under the model or insufficient information |
| Revision (Chapter 10) | Current plan, observations, execution history and remaining budget | Revised plan, affected steps and reason for stopping | Preserve effects already observed and investigate unresolved writes |
| Tool selection (Chapter 11) | Tool identity, catalog and schema versions, arguments and caller identity | An admissible call or a recorded rejection | Locate the failed check before changing tools or trying again |
| Execution (Chapter 12) | Validated request, current authority, intended effect, idempotency key and budget | Operation status, reconciliation, compensation or human intervention records | Query the original operation after a timeout |
| Verification (Chapter 13) | Acceptance criteria, events and independent observations | Pass, fail or uncertain, with grounds for recovery | Retain uncertainty where evidence is missing and verify again after recovery |

An in-memory ledger supports checks within one run. [Chapter 23](../part6/ch23_sessions_events_state.md) examines the events needed to recover that history across processes.

## Information passed between stages

A value in a plan, a value reported by a tool and a value read independently may share the same field name. Their evidential weight differs. Translating between schemas requires checking the object, version, units and source.

| Handoff | Information to retain | Checks at the receiving end |
| --- | --- | --- |
| Goal to planner | Target, condition version, prohibited actions, budget units | Can the goal be observed and the task planned? |
| Plan to controller | Dependencies, tool requirements, plan version, snapshot and scope of static checks | Do assumptions still hold at dispatch? |
| Revision to scheduler | Prior plan, observations, changes, history and remaining budget | Can the new plan take effect without repeating actions or racing another revision? |
| Tool selection to executor | Exact tool and catalog version, validated arguments, trusted caller context and call ID | Does current authority, including any required approval, cover this resource and intended effect? What identifies a retry? |
| Execution to verifier | Operation and attempt IDs, target, known effects, unknowns and status query | Which independent observations establish the goal? |
| Verification to planner, runtime and evaluator | Condition version, evidence, verdict, recovery prerequisites and stopping reason | Is the evidence still applicable? Does recovery preserve the goal and stay within authority? |

A catalog states what permissions a tool requires. The executor checks what the caller actually holds. Likewise, a successful tool response speaks only to the operation defined by its contract. The task may require additional evidence.

## Comparing experiments

Chapter 9 measures candidate validity and Chapter 11 measures selection accuracy over different populations. Chapter 12 counts duplicate effects and Chapter 13 assesses the goal. A correct refusal can protect a resource while leaving the task unfinished. Report calls, computation, elapsed time, tokens and monetary cost separately. [Chapter 34](../part8/ch34_capstone_reference_architectures.md) compares complete designs. [Part IX](../part9/index.md) covers implementation and testing.

## Four observations for one task

In this illustrative case the goal is to register exactly one ticket with the correct owner and attachments. Authorization covers registration alone.

| Observation | Conclusion | Next step |
| --- | --- | --- |
| A complete query by request ID finds one matching ticket with the right owner and attachments | Registration verified | Return the ID and time of verification |
| The response was lost and the request arrived again | Delivery records alone cannot establish the count | Check the original operation key and all tickets for this request |
| The write timed out and status queries are unavailable | Outcome unknown | Suspend writes, keep the key and escalate when the query budget runs out |
| Write access was revoked before dispatch | Call rejected | Record why and wait for renewed authority |

If the goal also requires approval, the first observation still establishes registration. The verifier now needs the decision and the version to which it applies.
