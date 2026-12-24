# Part I: Agentic AI Systems Foundations

Two systems can use the same model and differ substantially in what they can do on a user’s behalf. The difference lies partly in who selects the next action, who authorizes changes and what evidence brings the task to an end. These decisions determine what state the system needs to preserve and where human intervention is possible.

Chapter 1 examines autonomy at the level of individual decisions. Chapter 2 follows a model response into a feedback loop, where an observation can change the next action. Chapter 3 compares architectures by tracing the same task through their components. Chapter 4 follows these choices into operation. A change in policy, for instance, can invalidate an earlier evaluation even when the model and its prompt remain unchanged.

A useful design record names the decision, its owner, the evidence available at that point and the condition that ends the task. Part II examines how much of that record a model can see and what the host can infer from its response.

The simulated cases specify the objects, permissions and acceptance criteria for each task. Applying a design elsewhere requires checking those assumptions again. Even fields with the same name can refer to different objects. [Appendix C](../appendix_c_schemas.md) maps these objects across chapters.

## Chapters

- [Chapter 1: Introduction to Agentic AI](ch01_agentic_ai_overview.md)
- [Chapter 2: From Large Language Models to AI Agents](ch02_from_llms_to_agents.md)
- [Chapter 3: Foundations of Agent Architectures](ch03_agent_architecture.md)
- [Chapter 4: Agentic AI System Lifecycle and Design Principles](ch04_system_lifecycle_design.md)
