# Companion resources

The companion materials include programs, sample data, configurations, schemas, editable figures and tables, tests and run records. Parts I–VIII present the methods, cases and results in the text. Chapter 34 compares three projects. Part IX (Chapters 36–39) covers reproducible execution, testing, regression analysis and release drills.

Record the repository commit used for a run, then check the environment, inputs, permissions and scope of the evidence against the chapter. Fixed responses and logical clocks isolate protocol behavior. They cannot establish model quality or network performance. An implementation connected to a live service requires its own acceptance checks.

- [Configuration and run records](appendix_e_config.md) associate results with model, tool, prompt and knowledge versions.
- [Interfaces and schemas](appendix_c_schemas.md) distinguish shared meanings from local representations and identify incompatible versions or identifiers.
- [Security and governance](appendix_f_security.md) records which conditions were checked and which remain unverified.
- [Figures and tables](figures_tables.md) and the [reference index](reference_index.md) link to the discussion and sources.
- [Versions and corrections](afterword.md) covers citations to specific revisions, licensing and subsequent changes.

## Three implementations and their scope

- Chapters 9–13 · [Action pipeline](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/action_pipeline) combines planning, tool calls and independent checks of the resulting state.
- Chapter 34 · [Architecture comparison](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch34) compares handoffs and recovery across three architectures on the same 50 policies and 60 requests.
- Chapters 36–39 · [Runtime verification](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36) uses separate fixtures to examine interruptions after commit, testing and rollback. The project numbers recur across chapters, but the measurements cannot be pooled.

## Resources by chapter

The [study archive](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/studies) separates model responses from local simulations for Chapters 5–8 and 28–30. Chapter 18 compares organizations in a separate discrete-event model. The experiments in Chapters 19–21 share the [Chapter 36 environment](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/STUDIES.md).

| Chapter | Companion materials |
| --- | --- |
| [Chapter 1](part1/ch01_agentic_ai_overview.md) | [Refund requirements and 12 classification examples](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch01) |
| [Chapter 2](part1/ch02_from_llms_to_agents.md) | [20 tasks, a failure catalog and three offline replay paths](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch02) |
| [Chapter 3](part1/ch03_agent_architecture.md) | [Local schemas, a minimal loop and ten contract replays](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch03) |
| [Chapter 4](part1/ch04_system_lifecycle_design.md) | [Design decisions and lifecycle gates for a procurement draft](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch04) |
| [Chapter 5](part2/ch05_prompt_instruction_hierarchies.md) | [Prompt bundles and refund reviews](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch05) |
| [Chapter 6](part2/ch06_context_structured_outputs.md) | [Context manifests and output validation](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch06) |
| [Chapter 7](part2/ch07_model_routing_contracts.md) | [Routing tasks and costs](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch07) |
| [Chapter 8](part2/ch08_foundation_model_reasoning.md) | [Reasoning strategies and verification](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch08) |
| [Chapter 9](part3/ch09_task_decomposition_planning.md) | [Planning tasks, schema and validator](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch09/) |
| [Chapter 10](part3/ch10_iterative_reasoning_revision.md) | [Plan revision and comparison study](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch10/) |
| [Chapter 11](part3/ch11_tool_discovery_calling.md) | [Tool registry, discovery and selection study](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch11/) |
| [Chapter 12](part3/ch12_action_execution.md) | [Action execution, idempotency and side-effect boundaries](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch12/) |
| [Chapter 13](part3/ch13_action_traces_recovery.md) | [Trajectories, acceptance and recovery](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch13/) |
| [Chapter 14](part4/ch14_state_working_memory_context.md) | [Task state, working memory and representation study](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch14/) |
| [Chapter 15](part4/ch15_long_term_memory.md) | [Memory implementation and tests for identity, scope and deletion](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch15/) |
| [Chapter 16](part4/ch16_retrieval_knowledge_agents.md) | [Retrieval study](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch16/) and [shared retrieval corpus](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/policy_assistant/) |
| [Chapter 17](part4/ch17_reflection_adaptation.md) | [Adaptation, reflection and update acceptance study](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch17/) |
| [Chapter 18](part5/ch18_multi_agent_roles.md) | [Organization schedules and fault injection](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch18/), [Role permissions and exit conditions](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch36/fixtures/study/role_contracts.json) |
| [Chapter 19](part5/ch19_multi_agent_communication.md) | [Coordination faults and handoffs](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch19) |
| [Chapter 20](part5/ch20_collective_reasoning.md) | [Voting and evidence review trials](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch20) |
| [Chapter 21](part5/ch21_perception_environment.md) | [Observations and actions in two environments](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/ch21) |
| [Chapter 22](part6/ch22_orchestration_runtime.md) | [Asynchronous runtime](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch22/) |
| [Chapter 23](part6/ch23_sessions_events_state.md) | [Session state machine and event replay](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch23/) |
| [Chapter 24](part6/ch24_streaming_interrupts.md) | [Streaming interruption studies and run instructions](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch24/) |
| [Chapter 25](part6/ch25_multimodal_realtime.md) | [Multimodal coordination and degradation cases](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch25/) |
| [Chapter 26](part7/ch26_evaluation_methods.md) | [Synthetic trace scoring and paired resampling](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch26/), [Evaluation protocol](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/evaluation_protocol.md), [Metric dictionary](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/metric_dictionary.yaml), [Benchmark card](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch26/benchmark_card.md) |
| [Chapter 27](part7/ch27_benchmarking_capacity.md) | [Concurrent load generator and latency report](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch27/), [Capacity model](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/capacity_model.md), [Load profile](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/load_profile.yaml), [Profiling report](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/examples/ch27/profiling_report.md) |
| [Chapter 28](part7/ch28_reliability_failure.md) | [Fault matrix and incident review](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch28) |
| [Chapter 29](part7/ch29_security_safety_alignment.md) | [Threat model and safety criteria](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch29) |
| [Chapter 30](part7/ch30_production_governance.md) | [Release manifest and governance roles](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/model_studies/ch30) |
| [Chapter 31](part8/ch31_software_knowledge_work.md) | [Patch acceptance and research evidence checks](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch31) |
| [Chapter 32](part8/ch32_education_healthcare_finance.md) | [Domain scenarios and boundary cases](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch32/) |
| [Chapter 33](part8/ch33_enterprise_adoption.md) | [Enterprise adoption exercise](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch33/) |
| [Chapter 34](part8/ch34_capstone_reference_architectures.md) | [Single tasks and batch comparison for PRJ-1 to PRJ-3](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch34) |
| [Chapter 35](part8/ch35_open_problems.md) | [Research questions and evidence maturity](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch35/) |
| [Chapter 36](part9/ch36_reference_implementation.md) | [Reference implementation and reproducible studies](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/) |
| [Chapter 37](part9/ch37_agent_testing.md) | [Behavioral, integration and regression tests](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch37/) |
| [Chapter 38](part9/ch38_regression_fault_injection.md) | [Regression fixtures and fault-injection report](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch38/) |
| [Chapter 39](part9/ch39_deployment_continuous_delivery.md) | [Deployment drills, delivery acceptance and rollback records](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch39/) |
| [Appendix D](appendix_d_deployment.md) | [Configuration lifecycle drill](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/ch36/reports/study_20261120/deploy) |
| [Appendix G](appendix_g_failures.md) | [24 fault and recovery checks](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/tree/main/examples/appendix_g) |

The Chinese illustrations for Chapters 14–17 and 33–35 have separate [drawing scripts and registers](https://github.com/datascale-ai/engineering-agentic-ai-systems-book/blob/main/scripts/figures/README.md).

Software, original materials and third-party sources remain subject to their respective terms. Citing a source implies no endorsement and conveys no right to republish its figures or data.
