# Preface

How can a computer pursue a goal on its own as its surroundings change? This question has a long history in artificial intelligence. Much early work on planning and intelligent agents began with an explicit description of a task and investigated how to choose actions, use feedback and coordinate the efforts of several participants. Large language models have given researchers a new starting point. People can express their intentions in everyday language, and a system can draw on a model to interpret information scattered across documents, conversations and software interfaces. A single general-purpose model can now do some of the interpretive work that once required separate software for each domain.

The same model may serve many applications, yet a finding from one setting may not hold in another. To isolate the effect of a method, researchers specify the range of tasks, the tools available and the criteria for success. Engineers adopting the method must decide how to set those very conditions and how to sustain them over the lifetime of a service. The engineering significance of a research finding depends as much on the setting in which it will be applied as on the assumptions behind the experiment.

We wrote this book to bring these two perspectives together. The study of agents draws on artificial intelligence, software engineering, distributed systems and human–computer interaction. These fields often examine decisions, actions and even the completion of a task at different levels of detail. As agents take on a greater share of work that people and software perform together, those differences affect what we judge a system capable of doing and where we place responsibility for the outcome.

## Scope and approach

This handbook examines the design decisions that shape how agents powered by large language models operate in production. We follow a task from its inception to its conclusion, considering the judgments a model can make, the ways software organizes and constrains action, and the grounds on which people assess the outcome. This perspective also sets limits on our coverage. In discussing model training and inference, we concentrate on properties that affect system design. In discussing development frameworks, we examine the architectural choices they embody and the conditions under which those choices make sense.

We have paid particular attention to what makes a comparison informative. In studies of multi-agent systems, for instance, adding participants often gives a system more computing time, access to additional sources of information or more opportunities to correct errors. Distinguishing these effects helps establish how much the division of labor itself contributes. Questions of this kind have guided our choice of material throughout the book. For each method, we seek to explain the problem it addresses, the alternatives against which to judge it and how far the available evidence supports generalization.

The engineering cases serve a complementary purpose. An analysis often requires us to hold some conditions fixed. A case gives us an opportunity to examine those conditions afresh. Several chapters therefore return to the same task to explore different aspects of its design and implementation. Familiarity with the setting makes it easier to distinguish difficulties inherent in the problem from those introduced by a particular implementation.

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
