# Handbook of Engineering Agentic AI Systems: From LLMs to Production-Grade Agents

Delegating a task to an agent leaves some decisions open until execution. An agent can revise a plan in light of new evidence, yet it may also keep acting after an assumption has ceased to hold. This handbook follows a task from the initial request to its outcome, examining who makes each decision, what limits external actions and how to verify the result.

## Structure of the handbook

![The nine parts progress from goals and model interaction through action, memory, coordination and runtime design to evaluation, applications and deployment. Operational evidence feeds back into design.](../images/Yu-FrontMatter-Fig01-EN.svg)

*Fig. FM-1. From model interaction to production, test results and operational evidence inform the next design cycle.*

## Contents at a glance

The handbook comprises nine parts, 39 chapters and eight appendices. Parts I–III examine how systems choose and execute actions. Parts IV–VI explore how information, cooperation and runtime behavior shape those actions. Parts VII–IX test the resulting designs through evaluation, applications and engineering practice.

[Preface](preface.md) · [Abbreviations and Symbols](abbreviations.md) · [Authors and Contributors](authors.md) · [Figures and Tables](figures_tables.md)

- [Part I: Agentic AI Systems Foundations](part1/index.md) · Chapters 1–4
- [Part II: Model Interaction and Reasoning Foundations](part2/index.md) · Chapters 5–8
- [Part III: Core Agent Capabilities](part3/index.md) · Chapters 9–13
- [Part IV: Memory, Knowledge, and Agent Learning](part4/index.md) · Chapters 14–17
- [Part V: Multi-Agent and Environment Interaction Systems](part5/index.md) · Chapters 18–21
- [Part VI: Runtime Engineering and Interaction Infrastructure](part6/index.md) · Chapters 22–25
- [Part VII: Evaluation, Trustworthiness, and Production Governance](part7/index.md) · Chapters 26–30
- [Part VIII: Applications, Capstone Projects, and Future Directions](part8/index.md) · Chapters 31–35
- [Part IX: Engineering Practice, Runnable Code, and Testing](part9/index.md) · Chapters 36–39

## Chapters by part

### Part I: Agentic AI Systems Foundations

Goals, state, actions and feedback give us a way to distinguish what a model can do from what a system may do. The decisions delegated to an agent shape its architecture and lifecycle.

- [Part overview](part1/index.md)
- [Chapter 1: Introduction to Agentic AI](part1/ch01_agentic_ai_overview.md)
- [Chapter 2: From Large Language Models to AI Agents](part1/ch02_from_llms_to_agents.md)
- [Chapter 3: Foundations of Agent Architectures](part1/ch03_agent_architecture.md)
- [Chapter 4: Agentic AI System Lifecycle and Design Principles](part1/ch04_system_lifecycle_design.md)

### Part II: Model Interaction and Reasoning Foundations

The same passage can be a user instruction or material retrieved from a document. Its source matters when assembling context, interpreting outputs and choosing a reasoning strategy within cost and latency limits.

- [Part overview](part2/index.md)
- [Chapter 5: Prompting and Instruction Hierarchies](part2/ch05_prompt_instruction_hierarchies.md)
- [Chapter 6: Context Engineering and Structured Outputs](part2/ch06_context_structured_outputs.md)
- [Chapter 7: Model Selection, Routing, and Capability Contracts](part2/ch07_model_routing_contracts.md)
- [Chapter 8: Reasoning with Foundation Models](part2/ch08_foundation_model_reasoning.md)

### Part III: Core Agent Capabilities

How does a step in a plan become an operation in an external system? Following the task from decomposition and revision through tool selection and execution reveals what evidence justifies a retry.

- [Part overview](part3/index.md)
- [Chapter 9: Task Decomposition and Planning](part3/ch09_task_decomposition_planning.md)
- [Chapter 10: Iterative Reasoning and Plan Revision](part3/ch10_iterative_reasoning_revision.md)
- [Chapter 11: Tool Discovery, Selection, and Calling](part3/ch11_tool_discovery_calling.md)
- [Chapter 12: Action Execution and External Operations](part3/ch12_action_execution.md)
- [Chapter 13: Action Traces, Verification, and Recovery](part3/ch13_action_traces_recovery.md)

### Part IV: Memory, Knowledge, and Agent Learning

A policy change can invalidate a useful precedent. Working memory, long-term memory and external knowledge change on different schedules, with consequences for retrieval, reflection and future decisions.

- [Part overview](part4/index.md)
- [Chapter 14: Agent State, Working Memory, and Context Management](part4/ch14_state_working_memory_context.md)
- [Chapter 15: Long-Term Memory and Personalization](part4/ch15_long_term_memory.md)
- [Chapter 16: Retrieval-Augmented and Knowledge-Driven Agents](part4/ch16_retrieval_knowledge_agents.md)
- [Chapter 17: Reflection, Self-Correction, and Continuous Adaptation](part4/ch17_reflection_adaptation.md)

### Part V: Multi-Agent and Environment Interaction Systems

Additional agents can contribute independent evidence or repeat the same error. Roles, communication and collective reasoning shape how a group reaches a decision and responds to new observations.

- [Part overview](part5/index.md)
- [Chapter 18: Multi-Agent Roles and Organizational Structures](part5/ch18_multi_agent_roles.md)
- [Chapter 19: Multi-Agent Communication and Coordination](part5/ch19_multi_agent_communication.md)
- [Chapter 20: Collective Reasoning, Debate, and Negotiation](part5/ch20_collective_reasoning.md)
- [Chapter 21: Agent Perception and Environment Interaction](part5/ch21_perception_environment.md)

### Part VI: Runtime Engineering and Interaction Infrastructure

A request may still be running after a user interrupts a conversation. Orchestration, session state, flow control and the timing of multimodal events determine which results remain valid.

- [Part overview](part6/index.md)
- [Chapter 22: Agent Orchestration and Execution Runtimes](part6/ch22_orchestration_runtime.md)
- [Chapter 23: Sessions, Events, and State Machines](part6/ch23_sessions_events_state.md)
- [Chapter 24: Streaming Pipelines, Flow Control, and User Interrupts](part6/ch24_streaming_interrupts.md)
- [Chapter 25: Multimodal Interaction and Real-Time Coordination](part6/ch25_multimodal_realtime.md)

### Part VII: Evaluation, Trustworthiness, and Production Governance

A faster release may simply reject more difficult tasks. Comparing quality, load and recovery under matched conditions gives operators a basis for assessing safety and deciding whether to deploy.

- [Part overview](part7/index.md)
- [Chapter 26: Agent Evaluation Methods](part7/ch26_evaluation_methods.md)
- [Chapter 27: Benchmarking, Performance Analysis, and Capacity Planning](part7/ch27_benchmarking_capacity.md)
- [Chapter 28: Reliability and Failure Engineering](part7/ch28_reliability_failure.md)
- [Chapter 29: Security, System Safety, and Alignment](part7/ch29_security_safety_alignment.md)
- [Chapter 30: Production Deployment, Monitoring, and Governance](part7/ch30_production_governance.md)

### Part VIII: Applications, Capstone Projects, and Future Directions

Across software development, knowledge work, education, health care and finance, professional standards shape which errors matter and what evidence must be retained. Three projects compare the conditions under which different architectures work.

- [Part overview](part8/index.md)
- [Chapter 31: Agentic AI for Software Engineering and Knowledge Work](part8/ch31_software_knowledge_work.md)
- [Chapter 32: Agentic AI in Education, Healthcare, and Finance](part8/ch32_education_healthcare_finance.md)
- [Chapter 33: Enterprise Agent Systems and Practice Adoption](part8/ch33_enterprise_adoption.md)
- [Chapter 34: Capstone Projects and Reference Architectures](part8/ch34_capstone_reference_architectures.md)
- [Chapter 35: Open Problems and Future Directions](part8/ch35_open_problems.md)

### Part IX: Engineering Practice, Runnable Code, and Testing

A reproducible environment and fixed inputs support unit, integration and end-to-end tests. Fault injection, regression checks and deployment drills then test whether the system still meets its commitments after a change.

- [Part overview](part9/index.md)
- [Chapter 36: Reference Implementation Architecture, Configuration, and Reproducible Environments](part9/ch36_reference_implementation.md)
- [Chapter 37: Agent Unit, Integration, and End-to-End Testing](part9/ch37_agent_testing.md)
- [Chapter 38: Evaluation Regression, Fault Injection, and Observability Testing](part9/ch38_regression_fault_injection.md)
- [Chapter 39: Deployment Drills, Continuous Delivery, and Engineering Capstone](part9/ch39_deployment_continuous_delivery.md)

## Appendices

- [Appendix A: Terms and Abbreviations](appendix_a_terms.md)
- [Appendix B: Agent Evaluation Metrics and Measurement](appendix_b_metrics.md)
- [Appendix C: Interfaces, Schemas, and Event Traces](appendix_c_schemas.md)
- [Appendix D: Deployment Tiers and Acceptance Templates](appendix_d_deployment.md)
- [Appendix E: Model, Tool, Prompt, and Knowledge Configuration Records](appendix_e_config.md)
- [Appendix F: Security, Privacy, and Governance Checklist](appendix_f_security.md)
- [Appendix G: Fault Diagnosis and Recovery Handbook](appendix_g_failures.md)
- [Appendix H: References and Further Reading](appendix_h_reading.md)

## Indexes and resources

[Reference Index](reference_index.md) · [Subject Index](topic_index.md) · [Name and Organization Index](name_index.md) · [Companion resources](asset_contract.md) · [Afterword and Version Notes](afterword.md)
