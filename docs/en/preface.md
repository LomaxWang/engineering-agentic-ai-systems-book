# Preface

How can a computer pursue a goal on its own as its surroundings change? This question has a long history in artificial intelligence. Much early work on planning and intelligent agents began with an explicit description of a task and investigated how to choose actions, use feedback and coordinate the efforts of several participants. Large language models have given researchers a new starting point. People can express their intentions in everyday language, and a system can draw on a model to interpret information scattered across documents, conversations and software interfaces. A single general-purpose model can now do some of the interpretive work that once required separate software for each domain.

A task may involve many decisions. In the meantime, a user can revise the goal, a source can change and an external service may complete its work after the conversation ends. Even a faithful interpretation of the initial request may no longer justify an action by the time it takes effect. How independently a system can work depends on the judgments its model can make, how the software handles change and which decisions people are willing to delegate.

These changes complicate the application of research findings. To isolate the effect of a method, researchers often hold tools, information sources and computing budgets fixed. In a deployed system, engineers must choose those very conditions. In turn, recurring difficulties in practice can expose questions that the original experiment left open. We wrote this book to examine methods in agent research in light of the engineering conditions on which they depend.

## Scope and approach

This handbook examines the design decisions that shape how agents powered by large language models operate in production. We follow a task from its inception to its conclusion, considering the judgments a model can make, the ways software organizes and constrains action, and the grounds on which people assess the outcome. This perspective also sets limits on our coverage. In discussing model training and inference, we concentrate on properties that affect system design. In discussing development frameworks, we examine the architectural choices they embody and the conditions under which those choices make sense.

An existing workflow often provides a useful baseline. Knowing which tasks it handles and when it requires human judgment helps establish the costs and benefits of delegating decisions to an agent.

We have paid particular attention to what makes a comparison informative. In studies of multi-agent systems, for instance, adding participants often gives a system more computing time, access to additional sources of information or more opportunities to correct errors. Distinguishing these effects helps establish how much the division of labor itself contributes. Questions of this kind have guided our choice of material throughout the book. For each method, we seek to explain the problem it addresses, the alternatives against which to judge it and how far the available evidence supports generalization.

Several chapters revisit the same task under different conditions. In retrieval, we ask whether a system can find the original source for a judgment. In long-term memory, we ask whether the system continues to rely on that judgment after the source changes. Keeping the task constant helps locate the difficulty in source selection, retention or the treatment of new evidence.

## Organization of the book

The book comprises nine parts and 39 chapters. Figure FM-1 shows how the parts relate to one another and how experience in practice can lead designers to reconsider their initial assumptions.

<a id="fig-fm-1"></a>

![The nine parts progress from goals and model interaction through action, memory, coordination and runtime design to evaluation, applications and deployment. Operational evidence feeds back into design.](../images/Yu-FrontMatter-Fig01-EN.svg)

**Fig. FM-1** Organization of the handbook and the feedback from engineering practice to system design

Part I introduces the concepts, architectures and life cycle of agentic systems. Part II examines how instructions, context and model reasoning shape system behavior. Part III connects the judgments a model makes with their effects in the outside world through planning, tool use and action execution.

Part IV considers how agents draw on experience through memory, knowledge retrieval and learning. Part V extends the discussion to cooperation among agents and their interactions with the environment. Part VI examines the runtime systems that support these activities, with particular attention to concurrency, sustained interaction and recovery after interruption.

Part VII covers evaluation, reliability, safety, security and governance. Part VIII draws on applications in several fields and on integrated projects to explore how professional standards and organizational responsibilities influence technical choices. It also considers open research questions. Part IX offers reference implementations, tests and deployment exercises with which readers can examine selected designs under specified experimental conditions.

The [Introduction](reader_guide.md) suggests routes through the chapters by topic. The appendices bring together terminology, metric definitions, interface examples and operational records for comparison across chapters.

## Who this book is for

We hope the handbook will serve as a common reference for those who study and build agentic systems. Researchers may find assumptions worth investigating in the constraints that arise during operation. Systems architects can compare ways of assigning responsibilities and consider the consequences for evaluation and maintenance. For engineers who implement and operate services, the interfaces, tests and failure analyses offer ways to check those judgments in practice.

We also write for advanced undergraduates and graduate students with a background in computer science. By setting out the reasoning behind comparisons of methods, we hope to help them develop an independent judgment of how far a research finding applies.

Models and development tools have continued to evolve rapidly as we have written this book. Long after newer tools have superseded a particular model or framework discussed here, we hope readers will find these analyses useful in deciding which assumptions behind a design still hold and which conclusions deserve another look.
