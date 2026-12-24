# Preface

How can a computer pursue a goal on its own as its surroundings change? Research on planning, reasoning and multi-agent cooperation has long addressed how to select actions, revise plans in response to feedback and divide work among participants. Large language models have changed how people specify that work. A user can describe a goal in everyday language, and a system can draw on the same model to interpret technical documents, understand software interfaces and propose a course of action.

A task often requires a succession of decisions. While work is under way, users may revise their instructions, sources may change and an external service may complete an operation long after the conversation ends. Even a faithful interpretation of the initial request may no longer justify an action by the time it takes effect. How independently a system can work depends on the judgments its model can make, how the software handles change and which decisions people are willing to delegate.

These changes complicate the application of research findings. To isolate the effect of a method, researchers often hold tools, information sources and computing budgets fixed. In a deployed system, engineers must choose those very conditions. In turn, recurring difficulties in practice can expose questions that the original experiment left open. We wrote this book to examine methods in agent research in light of the engineering conditions on which they depend.

## Scope and approach

We take a systems engineering perspective on agents built around large language models. Our unit of analysis is a task from its inception to its conclusion. The model makes judgments, software coordinates execution, and people and organizations delegate authority and take responsibility for the consequences. A question about decision making in artificial intelligence thus becomes a question about interface design in software engineering, state management in distributed systems and the allocation of control in human–computer interaction.

This perspective has shaped our choice of material. We examine how model capabilities and limitations influence architecture and which design problems recur across successive generations of development frameworks. An existing workflow often provides a useful baseline. Understanding which tasks it handles and when it requires human judgment helps establish the costs and benefits of delegating decisions to an agent.

Comparisons between agent architectures call for equal care in choosing a baseline. In studies of multi-agent cooperation, adding participants often brings more computation, additional sources of information or more opportunities to correct errors. How much of the observed advantage would remain if a single agent had access to the same resources? Questions of this kind help explain why a method works and how far a finding may carry over to another system.

Several chapters revisit the same task under different conditions. In retrieval, we ask whether a system can find the original source for a judgment. In long-term memory, we ask whether the system continues to rely on that judgment after the source changes. Keeping the task constant helps locate the difficulty in source selection, retention or the treatment of new evidence.

## Organization of the book

Two questions run through the nine parts and 39 chapters of this book. How does a system translate human intent into action? How can people tell whether the outcome matches what they intended? Figure FM-1 shows how the parts fit together.

<a id="fig-fm-1"></a>

![The nine parts progress from goals and model interaction through action, memory, coordination and runtime design to evaluation, applications and deployment. Operational evidence feeds back into design.](../images/Yu-FrontMatter-Fig01-EN.svg)

**Fig. FM-1** Organization of the handbook and the feedback from engineering practice to system design

Parts I–III begin with a single agent. They examine the concepts and architecture of agentic systems, interaction with models and reasoning, and the planning and execution of actions. As a proposed course of action moves toward execution, the capabilities of tools, the caller’s authority and the means of verifying results become central design concerns.

Parts IV–VI extend the discussion to longer periods and more participants. Memory and knowledge allow past experience to inform current decisions. Cooperation allows agents to divide the work. Maintaining these arrangements during concurrent execution, handoffs and interruptions requires an understanding of how the runtime preserves task state.

Part VII examines evaluation, reliability, safety, security and governance in production. Part VIII draws on applications and integrated projects to explore how professional standards and organizational responsibilities shape architecture. It also considers open research questions. Part IX uses reference implementations, tests and deployment exercises to show how claims about system behavior can be examined in repeatable experiments.

## Who this book is for

We hope the handbook will serve as a common reference for researchers and practitioners. Researchers may find assumptions worth investigating in the constraints that arise during operation. Systems architects and technical leads can compare ways of assigning responsibilities and consider the consequences of today’s choices for maintenance and governance. For engineers who build and operate services, the interface examples, testing methods and failure analyses offer ways to check those judgments in practice.

We also write for advanced undergraduates and graduate students with a background in computer science. The [Introduction](reader_guide.md) suggests routes through the chapters by problem, bringing together the theoretical basis of a method, its implementation and the experimental findings.

Models and development tools have continued to evolve rapidly as we have written this book. Long after newer tools have superseded a particular model or framework discussed here, we hope readers will find these analyses useful in deciding which assumptions behind a design still hold and which conclusions deserve another look.
