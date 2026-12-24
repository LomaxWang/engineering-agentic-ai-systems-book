# Introduction

Designing an agentic system begins with a choice. Which steps can be specified in advance, and which decisions must wait for new information? A lookup service can follow a fixed sequence to retrieve documents, check versions and return results. When the documents disagree, the choice of what to look up next, whether to seek clarification and when to stop depends on the facts already established. Two systems can use the same language model and require very different control mechanisms.

This book examines how agents use feedback from their environment to complete tasks and when the benefits justify the cost. The discussion moves from decisions by a single agent to coordination among agents and operation over time. Model capabilities, software architecture and the division of responsibility within an organization all shape performance. Comparing designs requires attention to the information and authority available to each system, the outcomes it achieves and the time and resources it consumes.

## Readers and technical background

The book is intended for AI and software engineers, systems architects, researchers and graduate students. It assumes familiarity with programming, data structures, APIs and basic machine learning. Capacity analysis draws on elementary probability and statistics. Coordination and recovery draw on concurrency, persistence and distributed systems. The chapters introduce these concepts in context. No particular agent framework is assumed.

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

**Choosing an architecture.** Chapters 1–4 examine goals, authority and system boundaries. For an existing workflow, Chapters 2 and 9 help identify where dynamic planning might pay off. For a team of agents, read Chapters 18–20 alongside [Chapter 34](part8/ch34_capstone_reference_architectures.md) to weigh the value of independent judgment against coordination costs.

**Improving a knowledge assistant.** When an answer quotes a document accurately but reaches the wrong conclusion, Chapter 16 distinguishes a missed passage from a selection error or an inapplicable rule. If errors emerge only across turns or after a change of identity, Chapters 6, 14 and 15 trace what information persists and when it reenters the model input.

**Designing for recovery.** After a tool call times out, the caller may have no way to tell whether the operation took effect. Chapters 12 and 13 examine how to establish the outcome. Chapters 22–25 consider concurrency, reconnection and user interruption. [Chapter 36](part9/ch36_reference_implementation.md) provides a runnable implementation. Chapters 37–39 show how to test recovery, inject faults and rehearse rollback.

**Evaluating systems and research claims.** Chapters 26 and 27 examine how task selection, metrics and load shape comparisons. Chapters 28–30 address reliability, security and release risk. Chapters 31–33 examine how industry and organizational conditions alter these judgments. Chapter 35 discusses questions that remain open.

## Interpreting results

A rate is meaningful only with its population and observation window. In a retrieval experiment the denominator may be the queries with known answers. A service measure may include every admitted task, including those that ended in abstention or escalation. [Appendix B](appendix_b_metrics.md) describes measurement conventions. [Appendix C](appendix_c_schemas.md) gives examples of the events needed to reconstruct a task.

## Reproducing an observation

A reproducible record identifies the source revision, the input, the configuration and the result. Where an external service has changed, the original trace may still explain a decision even if a new run cannot reproduce it. [Appendix E](appendix_e_config.md) describes the configuration record. The [version notes](afterword.md) explain how to report a discrepancy.
