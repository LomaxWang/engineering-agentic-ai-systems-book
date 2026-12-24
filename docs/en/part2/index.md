# Part II: Model Interaction and Reasoning Foundations

A model may receive instructions, retrieved documents and tool results in adjacent passages. Their origins and authority differ. A similar distinction applies to outputs. A request can satisfy a schema while referring to a resource that belongs to another user. Format validation and access checks answer different questions.

Chapters 5–6 examine instructions, context and structured outputs. Chapters 7–8 consider model selection and reasoning strategies. Within a fixed budget, retaining another passage, generating another candidate or adding a verification step changes the resources available for the rest of the task.

## Chapters and reading progression

| Chapter | What the system controls | Key questions |
| --- | --- | --- |
| [Chapter 5: Prompting and Instruction Hierarchies](ch05_prompt_instruction_hierarchies.md) | Instruction sources, roles and prompt versions | Can external content change the task? How can a regression test detect the effects of a prompt revision? |
| [Chapter 6: Context Engineering and Structured Outputs](ch06_context_structured_outputs.md) | Context selection, budgets, schemas and output validation | Does a parseable result respect business relationships and current permissions? |
| [Chapter 7: Model Selection, Routing, and Capability Contracts](ch07_model_routing_contracts.md) | Model capabilities, escalation, fallback and cost | When should the router switch models? Does the replacement meet the same contract? |
| [Chapter 8: Reasoning with Foundation Models](ch08_foundation_model_reasoning.md) | Decomposition, candidate generation, verification, search and stopping | Does extra computation improve the outcome? Which intermediate results can be checked independently? |

Chapters 5–6 establish the conditions on requests and responses that still apply when Chapter 7 substitutes a model or Chapter 8 changes the reasoning procedure. Even a more capable model requires checks on the provenance of its inputs, its resource use and the validity of its outputs.

## Inputs, outputs and subsequent decisions

The goals, constraints and capability requirements in Part I determine how a request is assembled. The result is a request with a known source and version, followed by a candidate that has passed specified checks. Part III examines plan feasibility, tool access and external effects. Part IV considers how information persists or expires between steps. Part VII provides methods for comparing outcomes.

Worked examples, CPU simulations and measurements of actual models support different conclusions. A comparison holds the task and available information fixed and accounts separately for generation, verification, escalation and recovery costs. A validated output supplies input to the next component. Establishing that an external task has finished requires evidence of its outcome.
