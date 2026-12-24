# Part I: Agentic AI Systems Foundations

Two systems can use the same model and differ substantially in what they can do on a user’s behalf. A model can propose an action without having the authority to carry it out. A prototype can complete a task once while leaving open who will detect and resolve a failure on the next run. Defining the task, the parties involved and the limits of delegated authority establishes the context in which goals, state, actions and feedback have meaning.

## Chapters and reading progression

| Chapter | Central question | Design implications |
| --- | --- | --- |
| [Chapter 1: Introduction to Agentic AI](ch01_agentic_ai_overview.md) | How do model capabilities, control structure and autonomy differ? | Define the goal and permitted actions, then decide whether the task calls for dynamic control. |
| [Chapter 2: From Large Language Models to AI Agents](ch02_from_llms_to_agents.md) | How does uncertainty in a model response affect a feedback loop? | Distinguish proposing an action, observing its effects and verifying the outcome independently. |
| [Chapter 3: Foundations of Agent Architectures](ch03_agent_architecture.md) | How do components coordinate through state, interfaces and traces? | Compare architectures and specify the responsibilities of interchangeable components. |
| [Chapter 4: Agentic AI System Lifecycle and Design Principles](ch04_system_lifecycle_design.md) | What makes a prototype ready for evaluation and deployment? | Trace engineering decisions from requirements and design through implementation, evaluation and operation. |

The chapters follow the progression from task definition to operation. For an existing application, Chapter 1 helps identify which decisions the system may make. Chapters 3–4 then help locate gaps in the architecture or lifecycle. The task determines whether multiple agents, long-term memory or an open-ended control loop are warranted.

## From system boundaries to implementation

A design needs to specify how progress is observed, which actions are permitted, who maintains state, when execution must stop and what evidence establishes completion. Part II examines how these decisions constrain requests to a model. Part III follows them into plans and external operations. Parts VI and VII examine how they hold up under concurrent execution, recovery, evaluation and production governance.

The simulated cases specify the objects, permissions and acceptance criteria for each task. Applying a design elsewhere requires checking those assumptions again. Even fields with the same name can refer to different objects. [Appendix C](../appendix_c_schemas.md) maps these objects across chapters.
