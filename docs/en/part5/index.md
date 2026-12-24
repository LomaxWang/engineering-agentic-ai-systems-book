# Part V: Multi-Agent and Environment Interaction Systems

## How specialization changes a decision

Agreement among agents may simply reflect a shared, outdated record. Disagreement can be more informative when one agent derives expected behavior from a specification and another independently observes a running system. The value of specialization depends in part on what each agent can observe and how often their errors share a common cause.

A single agent can already call tools concurrently. Comparing organizational designs under the same resource budget requires including dispatch, waiting and aggregation in the critical path. Even when every worker finishes early, a late observation may still delay the final decision.

Coordination involves both information and authority. A worker’s observations may remain useful after its right to act expires. This distinction connects role assignment, communication, collective reasoning and environmental interaction.

## Questions and evidence

| Chapter | Question | Evidence |
| --- | --- | --- |
| [Chapter 18: Multi-Agent Roles and Organizational Structures](ch18_multi_agent_roles.md) | Where does specialization save time? | Single-agent concurrency, critical path and total work |
| [Chapter 19: Multi-Agent Communication and Coordination](ch19_multi_agent_communication.md) | Which messages remain valid after reassignment? | Authoritative records, assignment generations and candidate IDs |
| [Chapter 20: Collective Reasoning, Debate, and Negotiation](ch20_collective_reasoning.md) | When does consensus warrant review? | Freshness, shared sources and dissenting evidence |
| [Chapter 21: Agent Perception and Environment Interaction](ch21_perception_environment.md) | Is an observation still valid at the time of action? | Observation versions, capture times and feedback |

These questions extend [planning](../part3/ch09_task_decomposition_planning.md), [execution](../part3/ch12_action_execution.md) and [verification](../part3/ch13_action_traces_recovery.md). [Chapter 16](../part4/ch16_retrieval_knowledge_agents.md) covers evidence retrieval and [Chapter 23](../part6/ch23_sessions_events_state.md) covers durable session history.

## Information and authority in a handoff

A new worker needs the task revision, input versions and current owner. The task ID can survive a revision. A handoff neither resets the budget nor changes the identity of an outstanding operation.

| Interface | Participants | Conditions for use | Chapter |
| --- | --- | --- | --- |
| Role contract | Chapter 18 supplies roles for coordination, collective reasoning and the runtime | Specify inputs, authority, outputs, verifier and exit conditions, with one accountable owner per root task | [Role contracts](ch18_multi_agent_roles.md) |
| Coordination message | Sender and research, execution or verification workers | Check task and parent IDs, message ID, revision, assignment generation, candidate, lease and deadline. Authenticate the sender through a trusted channel | [Communication](ch19_multi_agent_communication.md) |
| Candidate and evidence | Researcher and verifier or judge | Bind digest, source version, scope and counterevidence to the current task and candidate | [Collective reasoning](ch20_collective_reasoning.md) |
| Budget and final state | Coordinator and all roles | Preserve authorization and message limits, deadline and completion, cancellation or escalation status. The owner remains accountable when a worker exits | [Role budgets](ch18_multi_agent_roles.md) |
| Environment adapter | Observer, executor and runtime | Associate `observe/act/query/reset` with the episode, version, capture time, action ID and queryable feedback | [Environment interaction](ch21_perception_environment.md) |
| Verification | Independent verifier and owner | Read the affected fields externally and check for duplicates, refusal or uncertainty | [Independent verification](ch21_perception_environment.md) |

[Appendix C](../appendix_c_schemas.md) describes schema compatibility. A role name in a message cannot authenticate a remote participant. The local examples assume trusted process identities.

## An observation that arrives after reassignment

Suppose one worker checks an interface specification and another tests the implementation. The test worker loses contact and the coordinator reassigns its work. A late report from the original worker describes a failure on a boundary input. All the replacement worker’s tests passed.

The assignment generation identifies who can issue a decision. To explain the discrepancy, the verifier must compare code revisions, environments and inputs. If the replacement omitted the boundary input, the report offers a counterexample worth investigating. If it concerns an earlier revision, the verifier needs to retest the current one.

This illustration concerns the interpretation of evidence. The coordination faults in Chapter 19, scripted decisions in Chapter 20, interactions in Chapter 21 and PRJ-2 in [Part IX](../part9/index.md) have separate task IDs and denominators. Pooling their success rates would obscure these differences. See [Chapter 36](../part9/ch36_reference_implementation.md) for persistence and recovery, [Chapter 37](../part9/ch37_agent_testing.md) for independent verification and [Appendix D](../appendix_d_deployment.md) for deployment conditions.
