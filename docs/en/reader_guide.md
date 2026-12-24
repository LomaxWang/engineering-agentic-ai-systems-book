# Introduction

Consider a request to reimburse a hotel stay. An assistant may find a policy, quote the nightly limit and prepare a claim. Each step changes the question that the system must answer. Was the policy in force on the date of travel? Does it cover this employee? May the assistant submit a claim on the employee’s behalf? Can it verify that the finance service recorded exactly one submission? A strong retrieval score bears on only part of the first question.

## Scope and background

This handbook approaches these questions from the perspective of system design. It is intended for researchers, graduate students, software and AI engineers, architects and technical leads. The discussion assumes familiarity with programming, data structures, APIs and the basic concepts of machine learning. Capacity analysis draws on elementary probability and statistics. The chapters on coordination and recovery use concepts from concurrency, persistence and distributed systems.

A model proposes an action. The host checks its arguments, principal and scope. The service may then accept the operation for processing. In the reimbursement example, drafting, submission, approval and payment are four separate operations. A submission receipt establishes only one of them. [Table 1.10](part1/ch01_agentic_ai_overview.md#tab-1-10) maps these decisions to the capabilities they require.

## Guide to the nine parts

| Part | Chapters | Central question |
| --- | --- | --- |
| [Part I: Agentic AI Systems Foundations](part1/index.md) | 1–4 | Which decisions depend on feedback, and which actions require separate authority? |
| [Part II: Model Interaction and Reasoning Foundations](part2/index.md) | 5–8 | How can instructions and evidence form a verifiable model request? |
| [Part III: Core Agent Capabilities](part3/index.md) | 9–13 | How does a plan become an external operation whose effects can be checked? |
| [Part IV: Memory, Knowledge, and Agent Learning](part4/index.md) | 14–17 | What can persist, and when must it be corrected or withdrawn? |
| [Part V: Multi-Agent and Environment Interaction Systems](part5/index.md) | 18–21 | What independent information does specialization add, and what does coordination cost? |
| [Part VI: Runtime Engineering and Interaction Infrastructure](part6/index.md) | 22–25 | How do concurrency, interruption and recovery affect task state? |
| [Part VII: Evaluation, Trustworthiness, and Production Governance](part7/index.md) | 26–30 | Under what load and risk conditions can a release proceed? |
| [Part VIII: Applications, Capstone Projects, and Future Directions](part8/index.md) | 31–35 | How do domain constraints and responsibilities affect architecture choices? |
| [Part IX: Engineering Practice, Runnable Code, and Testing](part9/index.md) | 36–39 | Which repeatable tests can establish what recovery and rollback preserve? |

## Reading by engineering problem

| Problem | Starting point | Evidence to examine |
| --- | --- | --- |
| Designing a first system | Parts I–III, then Chapters 14, 16, 22 and 26 | The smallest feedback loop that can verify the goal and stop safely |
| Revising a knowledge assistant | Chapters 14–17, 6, 13 and 29 | Source versions, access decisions and the support for each claim |
| Building an execution platform | Chapters 3, 12–13, 22–25 and 27–30 | Durable state, cancellation boundaries, queue behavior and recovery records |
| Comparing architectures | Chapters 18–21 and 31–35 | Information available to each role, coordination costs and responsibility for the outcome |
| Assessing a release | Chapters 26–30 and 36–39 | A fixed evaluation set, comparable versions, failure traces and rollback evidence |

The [contents](index.md) link to the nine parts. The chapter sequence follows design dependencies. In operation these dependencies run in both directions. A service that lacks a reliable lookup by business key, for instance, changes which retries a planner can safely authorize.

## Comparing the projects

Chapter 34 compares architectures on a common set of expense requests. Chapter 36 introduces a separate implementation for examining behavior during execution and recovery. Both use the labels PRJ-1 through PRJ-3 to denote design goals. Their implementations and task sets differ. A comparison of results requires a common task definition, environment and outcome measure.

## Interpreting results

A rate is meaningful only with its population and observation window. In a retrieval experiment the denominator may be the queries with known answers. A service measure may include every admitted task, including those that ended in abstention or escalation. [Appendix B](appendix_b_metrics.md) describes measurement conventions. [Appendix C](appendix_c_schemas.md) gives examples of the events needed to reconstruct a task.

## Reproducing an observation

A reproducible record identifies the source revision, the input, the configuration and the result. Where an external service has changed, the original trace may still explain a decision even if a new run cannot reproduce it. [Appendix E](appendix_e_config.md) describes the configuration record. The [version notes](afterword.md) explain how to report a discrepancy.
