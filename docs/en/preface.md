# Preface

How can a computer pursue a goal on its own as its surroundings change? Research on planning, reasoning and multi-agent cooperation has long addressed how to select actions, revise plans in response to feedback and divide work among participants. Large language models have changed how people specify that work. A user can describe a goal in everyday language, and a system can draw on the same model to interpret technical documents, understand software interfaces and propose a course of action.

A task often requires a succession of decisions. While work is under way, users may revise their instructions, sources may change and an external service may complete an operation long after the conversation ends. Even a faithful interpretation of the initial request may no longer justify an action by the time it takes effect. How independently a system can work depends on the judgments its model can make, how the software handles change and which decisions people are willing to delegate.

These changes complicate the application of research findings. To isolate the effect of a method, researchers often hold tools, information sources and computing budgets fixed. In a deployed system, engineers must choose those very conditions. In turn, recurring difficulties in practice can expose questions that the original experiment left open. We wrote this book to examine methods in agent research in light of the engineering conditions on which they depend.

## Scope and approach

We take a systems engineering perspective on agents built around large language models. Our unit of analysis is a task from its inception to its conclusion. The model makes judgments, software coordinates execution, and people and organizations delegate authority and take responsibility for the consequences. A question about decision making in artificial intelligence thus becomes a question about interface design in software engineering, state management in distributed systems and the allocation of control in human–computer interaction.

This perspective has shaped our choice of material. We examine how model capabilities and limitations influence architecture and which design problems recur across successive generations of development frameworks. An existing workflow often provides a useful baseline. Understanding which tasks it handles and when it requires human judgment helps establish the costs and benefits of delegating decisions to an agent.

## Delegating decisions and constraining actions

One question arises early in the design of an agentic system. Which decisions should the developer encode in advance, and which should the agent make as the task unfolds? The same language model can perform a single step in a prescribed workflow or select tools, revise the sequence of actions and decide when to stop. These designs make different demands on the model’s judgment and on the software around it.

One reason to defer a decision is that some information becomes available only through action. A query may rule out the most promising approach. A test may reveal a constraint that the original plan overlooked. A fixed workflow can branch on these observations when the outcomes and responses are known in advance. A harder problem arises when new information changes the interpretation of the task enough to require a different decomposition. The ability to revise a plan can then extend the range of tasks the system can handle.

As execution paths become harder to anticipate, it becomes more important to identify constraints that hold across all of them. An agent may choose the order in which to consult sources, yet each access must fall within its authority. If an operation must take effect at most once, the system needs a record of the original attempt even after abandoning the plan that led to it. Greater discretion in choosing actions can therefore place greater demands on access control and state management.

Evaluation extends over the life of a task. Two paths can yield equally good results at different costs in time, computation and human intervention. Conversely, identical final replies may accompany different changes in the external world. A comparison needs to establish both what each system accomplished under the stated conditions and how it did so.

Comparisons between agent architectures call for equal care in choosing a baseline. In studies of multi-agent cooperation, adding participants often brings more computation, additional sources of information or more opportunities to correct errors. How much of the observed advantage would remain if a single agent had access to the same resources? Questions of this kind help explain why a method works and how far a finding may carry over to another system.

## Organization of the book

The handbook comprises nine parts and 39 chapters. Figure FM-1 places a possible sequence of actions during a task on the left and the topics of the nine parts in the center. The platform services on the right support the agent throughout the task. An agent may need to discover which tools are available when planning, obtain authorization before using a tool and consult its records when verifying the outcome.

<a id="fig-fm-1"></a>

![An agent interprets a task, plans, acts, verifies the outcome and updates memory. Verification can trigger replanning. The nine parts and their chapter ranges appear between this cycle and shared platform services. Engineering principles span all nine parts.](../images/Yu-FrontMatter-Fig01-EN.svg)

**Fig. FM-1** The nine parts of the handbook and the agent execution cycle

The arrow from verification back to planning illustrates a fundamental question in agent design. An action can reveal new information and change the conditions for the next action. When should the system follow its plan, and when should it reconsider? Parts I–III introduce agent architectures, examine how models reason with instructions and context, and explore how systems select tools, carry out plans and revise them in light of observed results.

A task may last several days or involve several agents. The next decision may depend on whether the information behind an earlier judgment is still current or whether another participant has already performed the same operation. Parts IV–VI examine how information travels across sessions and between participants, and how work continues after handoffs and interruptions. They approach these questions through memory and knowledge, cooperation and interaction with the environment, and runtime management of task state.

The engineering principles at the foot of the figure provide common criteria for comparing designs. To assess recovery, for example, we need to establish which operations took effect before an interruption, reproduce the interruption under the same conditions and verify the outcome after recovery. Part VII covers evaluation, reliability, safety, security and production governance. Part VIII draws on applications and capstone projects to examine how professional standards and organizational responsibilities shape design choices and to identify open research questions. Part IX uses reference implementations, tests and deployment exercises to examine how the designs perform in operation.

The table summarizes the central question of each part.

| Part | Chapters | Central question |
| --- | --- | --- |
| [Part I: Agentic AI Systems Foundations](part1/index.md) | 1–4 | How do model capability, control and authority to act differ? |
| [Part II: Model Interaction and Reasoning Foundations](part2/index.md) | 5–8 | How do instructions, context, model choice and inference affect judgments? |
| [Part III: Core Agent Capabilities](part3/index.md) | 9–13 | How can agents decompose tasks, revise plans and verify the effects of tool calls? |
| [Part IV: Memory, Knowledge, and Agent Learning](part4/index.md) | 14–17 | When should task state, long-term memory and external knowledge change? |
| [Part V: Multi-Agent and Environment Interaction Systems](part5/index.md) | 18–21 | What independent evidence does specialization add, and how do participants coordinate? |
| [Part VI: Runtime Engineering and Interaction Infrastructure](part6/index.md) | 22–25 | How do concurrency, disconnection and user interruption affect execution? |
| [Part VII: Evaluation, Trustworthiness, and Production Governance](part7/index.md) | 26–30 | How do performance, risk and workload inform release decisions? |
| [Part VIII: Applications, Capstone Projects, and Future Directions](part8/index.md) | 31–35 | How do professional standards and organizational responsibilities shape architecture? Which questions remain open? |
| [Part IX: Engineering Practice, Runnable Code, and Testing](part9/index.md) | 36–39 | How can teams reproduce experiments, inject faults and verify releases and rollbacks? |

## Who this book is for

We hope the handbook will serve as a common reference for researchers and practitioners. Researchers may find assumptions worth investigating in the constraints that arise during operation. Systems architects and technical leads can compare ways of assigning responsibilities and consider the consequences of today’s choices for maintenance and governance. For engineers who build and operate services, the interface examples, testing methods and failure analyses offer ways to check those judgments in practice.

Advanced undergraduates and graduate students with a background in computer science can follow a question across chapters to see how assumptions in a theoretical model enter an implementation and how experiments put them to the test.

## Reading by engineering problem

A single problem often spans several parts. Reasoning ability influences the quality of a proposed plan. Whether it remains feasible during execution also depends on how soon the system detects changes in the environment. Reading across parts brings the rationale for a method into contact with the conditions for implementing and evaluating it.

**Which decisions should an agent make?** [Chapter 2](part1/ch02_from_llms_to_agents.md) compares prescribed workflows with action selection driven by feedback. Chapters 7 and 8 examine model choice and reasoning. [Chapter 9](part3/ch09_task_decomposition_planning.md) and Chapter 10 turn to decomposition and revision. Together they help distinguish a plan that was never feasible from one that the system continued to follow after conditions changed.

**How can a system use prior knowledge and correct outdated judgments?** [Chapter 6](part2/ch06_context_structured_outputs.md) examines what enters a single model call. Chapters 14 and 15 extend the timescale to successive turns and long-term memory. [Chapter 16](part4/ch16_retrieval_knowledge_agents.md) and Chapter 17 consider external sources and the agent’s own experience. These chapters trace where a judgment came from, why it persisted and what needs to change when new evidence contradicts it.

**When do several agents outperform one?** [Chapter 18](part5/ch18_multi_agent_roles.md) through Chapter 20 examine specialization, communication and collective reasoning. [Chapter 34](part8/ch34_capstone_reference_architectures.md) compares complete architectures. The methods in Chapters 26 and 27 help assess whether the gains justify coordination costs under comparable information and computing budgets.

**How can actions remain consistent with observations as the environment changes?** [Chapter 21](part5/ch21_perception_environment.md) examines observation error and delay. Chapters 23 and 24 cover event order, streaming and interruption. [Chapter 25](part6/ch25_multimodal_realtime.md) brings these issues together in multimodal interaction. By the time a spoken instruction arrives, the display may have changed. Identifying the intended object requires knowing when each observation was made.

**What can safely resume after interruption?** Chapters 12 and 13 examine external effects to determine which work has already taken place. [Chapter 22](part6/ch22_orchestration_runtime.md) considers how the runtime maintains and recovers execution state. Chapter 28 examines failure propagation. [Chapter 36](part9/ch36_reference_implementation.md) through Chapter 39 cover implementation, testing, fault injection and release rollback.

**How far do experimental findings generalize?** [Chapter 26](part7/ch26_evaluation_methods.md) and Chapter 27 examine task selection, metrics and workload. Chapters 28–30 consider reliability, safety, security and governance. Comparing these conditions with the applications in Chapters 31–33 helps identify when an experiment needs to be repeated. [Chapter 35](part8/ch35_open_problems.md) examines open questions.

## Interpreting cases and experimental results

Several chapters revisit a task to compare designs under similar conditions. The criterion for success may change. In software maintenance, locating faulty code, producing a patch that passes existing tests and correcting the defect without introducing regressions require different evidence. Success at one stage can support the next without establishing its outcome.

Two percentages may also refer to different populations. A retrieval experiment may include only queries with known relevant documents. A service evaluation may cover every admitted request, including those for which the evidence was insufficient to answer. The difference between the rates cannot be attributed directly to a loss of accuracy during generation. [Appendix B](appendix_b_metrics.md) specifies measurement conventions.

Published findings depend on the conditions of the original study. A worked example illustrates what follows from a set of assumptions. A deterministic experiment can reproduce a specific event order, such as an interruption after a write commits but before its acknowledgment arrives. Estimating how often this happens in service and how long recovery takes requires measurements in that environment.

## Technical background and reference material

The book assumes familiarity with programming, data structures, software interfaces and basic machine learning. Capacity analysis draws on elementary probability and statistics. Coordination and recovery involve concurrency, persistence and distributed systems. No particular agent framework is assumed.

Equations, figures and tables are numbered by chapter. Symbols take their meanings and units from the local definitions. The [list of abbreviations and symbols](abbreviations.md) and [Appendix A](appendix_a_terms.md) cover terminology. The interfaces and event traces in [Appendix C](appendix_c_schemas.md) can be read alongside the deployment records in [Appendix D](appendix_d_deployment.md).

Reproduction begins with the code revision, inputs and effective configuration. [Appendix E](appendix_e_config.md) describes how to record models, tools, prompts and knowledge sources. [Appendix F](appendix_f_security.md) covers security and governance checks. [Appendix G](appendix_g_failures.md) covers diagnosis and recovery. The [version notes](afterword.md) describe the supporting materials.

Each chapter lists its references. [Appendix H](appendix_h_reading.md) organizes further reading by topic. The [subject index](topic_index.md) and [index of names and institutions](name_index.md) provide additional routes across chapters.

Models and development tools have continued to evolve rapidly as we have written this book. Long after newer tools have superseded a particular model or framework discussed here, we hope readers will find these analyses useful in deciding which assumptions behind a design still hold and which conclusions deserve another look.

## Code and data availability

The [public repository](https://github.com/datascale-ai/engineering-agentic-ai-systems-book) contains the reference implementations, synthetic tasks, tests and individual records for selected experiments. The [companion resource index](asset_contract.md) identifies the materials for each chapter. Chapters 34 and 36 use different implementations and task sets for architecture comparison and runtime verification. Record the commit and data version when reproducing a result. Archived responses allow rescoring even when a model provider has changed the service and a new request may yield a different response.
