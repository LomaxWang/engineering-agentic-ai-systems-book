# Appendix H: References and Further Reading

This appendix organizes sources by engineering question. Each entry identifies the original material, a question to bring to it, and the chapter bibliography that uses it. When chapters adopt different versions of a work, the bibliography links show the selected version and scope of use. See the chapter entries for access dates.

## H.1 State, memory, and cross-session capability

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-M01 | Sumers et al. (2023), [CoALA](https://arxiv.org/abs/2309.02427) | How does an agent architecture organize memory, action, and decision-making? Which categories are analytical rather than implementation requirements? | [Chapter 14](part4/ch14_state_working_memory_context.md#ref-14-2), [Chapter 15](part4/ch15_long_term_memory.md#ref-15-6) |
| H-M02 | Park et al. (2023), [Generative Agents](https://arxiv.org/abs/2304.03442) | How do experience, reflection, and relevance-based retrieval affect behavior in the simulation? How does the evaluation differ from an enterprise task? | [Chapter 14](part4/ch14_state_working_memory_context.md#ref-14-10), [Chapter 15](part4/ch15_long_term_memory.md#ref-15-1) |
| H-M03 | Packer et al. (2023), [MemGPT](https://arxiv.org/abs/2310.08560) | How does the system move information between memory tiers? How do storage capacity and correct use differ? | [Chapter 14](part4/ch14_state_working_memory_context.md#ref-14-3), [Chapter 15](part4/ch15_long_term_memory.md#ref-15-2) |
| H-M04 | Zhong et al. (2023), [MemoryBank](https://arxiv.org/abs/2305.10250) | How are personalization records formed and retained? How are changes in preferences evaluated? | [Chapter 15](part4/ch15_long_term_memory.md#ref-15-3) |
| H-M05 | Liu et al. (2024 journal article, 2023 preprint), [Lost in the Middle](https://arxiv.org/abs/2307.03172) | How does the position of evidence affect its use? What can go wrong even when the full input fits? | [Chapter 2](part1/ch02_from_llms_to_agents.md#ref-2-4), [Chapter 6](part2/ch06_context_structured_outputs.md#ref-6-2), [Chapter 14](part4/ch14_state_working_memory_context.md#ref-14-4), [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-8) |
| H-M06 | Maharana et al. (2024), [LoCoMo](https://arxiv.org/abs/2402.17753) | How are tasks and annotations for cross-session memory organized? | [Chapter 15](part4/ch15_long_term_memory.md#ref-15-4), [Chapter 35](part8/ch35_open_problems.md#ref-35-8) |
| H-M07 | Wu et al. (2024), [LongMemEval](https://arxiv.org/abs/2410.10813) | How does a long-term memory benchmark assess updates, time, and abstention? | [Chapter 15](part4/ch15_long_term_memory.md#ref-15-5), [Chapter 35](part8/ch35_open_problems.md#ref-35-9) |

Run the structured memory selection example before reading evaluations of open conversation. The example isolates identity, validity, and deletion rules. The benchmarks add extraction, temporal reasoning, and generation. Compare results using the same task denominator and judgment criteria.

## H.2 Knowledge retrieval and evidence

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-K01 | Robertson and Zaragoza (2009), [BM25 and Beyond](https://doi.org/10.1561/1500000019) | What do term-frequency saturation and length normalization do? How do choices about Chinese terms affect matching? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-9) |
| H-K02 | Karpukhin et al. (2020), [DPR](https://arxiv.org/abs/2004.04906) | How is a dual encoder trained and used for retrieval? How is it evaluated? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-5) |
| H-K03 | Lewis et al. (2020), [RAG](https://arxiv.org/abs/2005.11401) | How are retrieval and generation combined? How do answer correctness and evidence support differ as measures? | [Chapter 6](part2/ch06_context_structured_outputs.md#ref-6-9), [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-7) |
| H-K04 | Khattab and Zaharia (2020), [ColBERT](https://arxiv.org/abs/2004.12832) | How does late interaction balance representation capacity and retrieval cost? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-6) |
| H-K05 | Asai et al. (2024 conference paper, 2023 preprint), [Self-RAG](https://arxiv.org/abs/2310.11511) | How does the method learn retrieval, generation, and critique jointly? How does that differ from a simple loop? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-1) |
| H-K06 | Yan et al. (2024), [Corrective RAG](https://arxiv.org/abs/2401.15884) | How does a retrieval quality judgment affect the next attempt to obtain evidence? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-10) |
| H-K07 | Edge et al. (2024), [GraphRAG](https://arxiv.org/abs/2404.16130) | How do global summaries differ from local fact lookup? What evidence needs to be preserved when constructing the graph? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-4) |
| H-K08 | BAAI, [BGE model card for Chinese](https://huggingface.co/BAAI/bge-small-zh-v1.5) | How should an implementation record the query and passage encoders, vector operations, and model version? | [Chapter 16](part4/ch16_retrieval_knowledge_agents.md#ref-16-2) |

Read candidate recall, ranking, final generation, and computation cost separately. Authorization, effective dates, and organizational publication impose additional requirements beyond the evidence provided by an open-domain question answering result.

## H.3 Feedback, experience, and continual learning

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-L01 | Madaan et al. (2023), [Self-Refine](https://arxiv.org/abs/2303.17651) | How does self-feedback produce a candidate revision? Which tasks and stopping conditions affect the gains? | [Chapter 17](part4/ch17_reflection_adaptation.md#ref-17-1) |
| H-L02 | Shinn et al. (2023), [Reflexion](https://arxiv.org/abs/2303.11366) | How can verbal feedback become experience that affects subsequent attempts? | [Chapter 10](part3/ch10_iterative_reasoning_revision.md#ref-10-4), [Chapter 17](part4/ch17_reflection_adaptation.md#ref-17-2) |
| H-L03 | Huang et al. (2023), [Limits of self-correction](https://arxiv.org/abs/2310.01798) | Why can reasoning deteriorate when revisions lack external feedback? | [Chapter 17](part4/ch17_reflection_adaptation.md#ref-17-3) |
| H-L04 | Kirkpatrick et al. (2017 PNAS article, 2016 preprint), [EWC](https://doi.org/10.1073/pnas.1611835114) | How does continual parameter learning preserve earlier tasks? How does it differ from application memory? | [Chapter 17](part4/ch17_reflection_adaptation.md#ref-17-4), [Chapter 35](part8/ch35_open_problems.md#ref-35-5) |
| H-L05 | Wang et al. (2023), [Voyager](https://arxiv.org/abs/2305.16291) | How do curricula, skill libraries, and feedback work together? How does the Minecraft setting constrain transfer claims? | [Chapter 35](part8/ch35_open_problems.md#ref-35-4) |

Read successful studies alongside studies reporting failures. Check feedback sources, candidate selection, and budgets before comparing results. Experience can improve future behavior while model parameters remain fixed.

## H.4 Interactive environments, evaluation, and transfer

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-E01 | Liu et al. (2024 conference paper, 2023 preprint), [AgentBench](https://arxiv.org/abs/2308.03688) | Tasks, actions, and failure types across environments. | [Chapter 26](part7/ch26_evaluation_methods.md#ref-26-6), [Chapter 35](part8/ch35_open_problems.md#ref-35-1) |
| H-E02 | Zhou et al. (2024 conference paper, 2023 preprint), [WebArena](https://arxiv.org/abs/2307.13854) | Web state, action spaces, and task acceptance criteria. | [Chapter 13](part3/ch13_action_traces_recovery.md#ref-13-6), [Chapter 21](part5/ch21_perception_environment.md#ref-21-3), [Chapter 26](part7/ch26_evaluation_methods.md#ref-26-11), [Chapter 35](part8/ch35_open_problems.md#ref-35-7) |
| H-E03 | Jimenez et al. (2024 conference paper, 2023 preprint), [SWE-bench](https://arxiv.org/abs/2310.06770) | Real software issues, changes to code, test outcomes, and dataset splits. | [Chapter 26](part7/ch26_evaluation_methods.md#ref-26-3), [Chapter 31](part8/ch31_software_knowledge_work.md#ref-31-1), [Chapter 35](part8/ch35_open_problems.md#ref-35-2) |
| H-E04 | Xie et al. (2024), [OSWorld](https://arxiv.org/abs/2404.07972) | Desktop observations, actions across applications, and evaluation by execution. | [Chapter 21](part5/ch21_perception_environment.md#ref-21-4), [Chapter 35](part8/ch35_open_problems.md#ref-35-3) |
| H-E05 | Open X-Embodiment Collaboration (2023), [OXE and RT-X](https://arxiv.org/abs/2310.08864) | Data from multiple robots, positive transfer, and conditions on the target platform. | [Chapter 35](part8/ch35_open_problems.md#ref-35-6) |

Papers, leaderboards, and model capabilities can change. The handbook cites the task designs and mechanisms, and any performance result applies to its recorded version and setting. Check the version and license before using the data.

## H.5 Identity, provenance, adoption, and engineering standards

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-G01 | IETF (2025), [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) | Security practices for OAuth authorization. | [Chapter 11](part3/ch11_tool_discovery_calling.md#ref-11-9), [Chapter 33](part8/ch33_enterprise_adoption.md#ref-33-2) |
| H-G02 | IETF (2013), [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html) | Token revocation. | [Chapter 33](part8/ch33_enterprise_adoption.md#ref-33-3) |
| H-G03 | IETF (2015), [RFC 7662](https://www.rfc-editor.org/rfc/rfc7662.html) | Querying token status. | [Chapter 33](part8/ch33_enterprise_adoption.md#ref-33-4) |
| H-G04 | W3C (2013), [PROV-DM](https://www.w3.org/TR/prov-dm/) | Relationships among entities, activities, agents, and provenance. | [Chapter 13](part3/ch13_action_traces_recovery.md#ref-13-2), [Chapter 33](part8/ch33_enterprise_adoption.md#ref-33-5) |
| H-G05 | SQLite, [Transaction documentation](https://www.sqlite.org/lang_transaction.html) | Scope and limits of local transactions. | [Chapter 12](part3/ch12_action_execution.md#ref-12-10), [Chapter 34](part8/ch34_capstone_reference_architectures.md#ref-34-1), [Chapter 37](part9/ch37_agent_testing.md#ref-37-3) |
| H-G06 | Brynjolfsson, Li, and Raymond, [Generative AI at Work](https://www.nber.org/papers/w31161) | Work setting and variation in effects. The reported gains are specific to that study. | [Chapter 33](part8/ch33_enterprise_adoption.md#ref-33-1) |
| H-G07 | OWASP (2025), [LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | Distinguish external content from instruction sources. | [Chapter 14](part4/ch14_state_working_memory_context.md#ref-14-9), [Chapter 15](part4/ch15_long_term_memory.md#ref-15-7) |
| H-G08 | OWASP (2026), [LLM01 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) | Which inputs are untrusted, and how can a system verify the separation between instructions and data? | [Chapter 29](part7/ch29_security_safety_alignment.md#ref-29-5) |
| H-G09 | NIST (2023), [AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) | How do risk responsibilities and evidence inform design, measurement, and response? | [Chapter 1](part1/ch01_agentic_ai_overview.md#ref-1-3), [Chapter 4](part1/ch04_system_lifecycle_design.md#ref-4-9), [Chapter 26](part7/ch26_evaluation_methods.md#ref-26-7), [Chapter 29](part7/ch29_security_safety_alignment.md#ref-29-3), [Chapter 30](part7/ch30_production_governance.md#ref-30-4), [Chapter 32](part8/ch32_education_healthcare_finance.md#ref-32-3) |
| H-G10 | NIST (2024), [Generative Artificial Intelligence Profile](https://doi.org/10.6028/NIST.AI.600-1) | How do risks of generative AI inform evaluation and release governance? | [Chapter 26](part7/ch26_evaluation_methods.md#ref-26-2), [Chapter 29](part7/ch29_security_safety_alignment.md#ref-29-4) |
| H-G11 | Beyer et al., eds. (2016), [Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) | How do teams set service objectives and error budgets, and use them in release gates and fault exercises? | [Chapter 4](part1/ch04_system_lifecycle_design.md#ref-4-3), [Chapter 30](part7/ch30_production_governance.md#ref-30-1), [Chapter 30](part7/ch30_production_governance.md#ref-30-2), [Chapter 38](part9/ch38_regression_fault_injection.md#ref-38-6), [Chapter 39](part9/ch39_deployment_continuous_delivery.md#ref-39-5) |
| H-G12 | European Union (2024), [Artificial Intelligence Act](https://eur-lex.europa.eu/eli/reg/2024/1689) | Which obligations depend on whether an organization is a provider or deployer, on intended use, and on risk classification? | [Chapter 30](part7/ch30_production_governance.md#ref-30-6) |
| H-G13 | SLSA, [Provenance Specification v1.2](https://slsa.dev/spec/v1.2/provenance) | How can teams associate an artifact with its build record and verify that relationship in a release exercise? | [Chapter 36](part9/ch36_reference_implementation.md#ref-36-3), [Chapter 39](part9/ch39_deployment_continuous_delivery.md#ref-39-6) |

Standards specify interfaces and mechanisms. Organizations still need to define approval, responsibility, data use, and appeals. Record the configuration and test evidence when a system implements a standard.

## H.6 Foundations of architecture, reasoning, tools, and runtime

| Reading ID | Source | Question or use | Chapter bibliographies |
| --- | --- | --- | --- |
| H-F01 | Wei et al. (2022), [Chain-of-Thought](https://arxiv.org/abs/2201.11903) | How do task and scale affect reasoning prompts? What distinguishes a written rationale from a verifiable action? | [Chapter 8](part2/ch08_foundation_model_reasoning.md#ref-8-7) |
| H-F02 | Yao et al. (2023 conference paper, 2022 preprint), [ReAct](https://arxiv.org/abs/2210.03629) | How do reasoning and action alternate? How does an observation change the next step? | [Chapter 1](part1/ch01_agentic_ai_overview.md#ref-1-7), [Chapter 8](part2/ch08_foundation_model_reasoning.md#ref-8-3), [Chapter 9](part3/ch09_task_decomposition_planning.md#ref-9-8), [Chapter 10](part3/ch10_iterative_reasoning_revision.md#ref-10-3), [Chapter 11](part3/ch11_tool_discovery_calling.md#ref-11-2) |
| H-F03 | Schick et al. (2023), [Toolformer](https://arxiv.org/abs/2302.04761) | How does a model learn when to use a tool? How do training and runtime authorization differ? | [Chapter 11](part3/ch11_tool_discovery_calling.md#ref-11-1) |
| H-F04 | Wallace et al. (2024), [The Instruction Hierarchy](https://arxiv.org/abs/2404.13208) | How are instruction priorities assigned to messages? What checks establish instruction following and business authorization? | [Chapter 5](part2/ch05_prompt_instruction_hierarchies.md#ref-5-6), [Chapter 29](part7/ch29_security_safety_alignment.md#ref-29-8) |
| H-F05 | CNCF, [CloudEvents 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) | How does the specification define event identity, source, and type? Which business guarantees remain the protocol's responsibility? | [Chapter 3](part1/ch03_agent_architecture.md#ref-3-2), [Chapter 19](part5/ch19_multi_agent_communication.md#ref-19-4), [Chapter 23](part6/ch23_sessions_events_state.md#ref-23-6) |
| H-F06 | Smith (1980), [Contract Net Protocol](https://doi.org/10.1109/TC.1980.1675516) | Who announces, bids for, and assigns work? What business acceptance criteria must a coordination protocol also establish? | [Chapter 18](part5/ch18_multi_agent_roles.md#ref-18-3) |
| H-F07 | Little (1961), [Queueing formula L = λW](https://doi.org/10.1287/opre.9.3.383) | How do mean work in progress, arrival rate, and time in the system relate in steady state? | [Chapter 22](part6/ch22_orchestration_runtime.md#ref-22-3) |
| H-F08 | W3C, [Trace Context](https://www.w3.org/TR/trace-context/) | How can records from several components be correlated to investigate a failed request? | [Chapter 38](part9/ch38_regression_fault_injection.md#ref-38-8) |

The [Reference Index](reference_index.md) lists the bibliographies by chapter. Standard event envelopes support interoperability. Leases, idempotency, cancellation, and business acceptance depend on the application's own protocol. [Chapter 34](part8/ch34_capstone_reference_architectures.md) compares the responsibilities of three architectures. [Part IX](part9/index.md) uses an independent implementation to examine local writes, lost responses, and business state after retries.

## H.7 Example record and indexes

Entry `H-L02` records *Reflexion: Language Agents with Verbal Reinforcement Learning*, Shinn et al., 2023, arXiv:2303.11366, checked on 9 November 2026. Chapter 17 uses it to discuss verbal feedback and experience. The book's repair rates come from its own experiment. The record separates bibliographic identity, support for a claim, and local results.

For other routes through the book, see the [Subject Index](topic_index.md), [Name and Organization Index](name_index.md), and [Afterword and Version Notes](afterword.md). The [Reference Index](reference_index.md) provides chapter-by-chapter access to the English bibliographies currently available.

## H.8 Reading map for the nine parts

Start with a part overview for the relationships among chapters. The [Reference Index](reference_index.md) takes readers to specific sources by chapter.

| Part overview | What to examine |
| --- | --- |
| [I. Agentic AI Systems Foundations](part1/index.md) | Distinguish model output, action execution, and business acceptance before assigning autonomy and human responsibility. |
| [II. Model Interaction and Reasoning Foundations](part2/index.md) | Check instruction sources, structural validation, and capability contracts. Verify action authorization at execution. |
| [III. Core Agent Capabilities](part3/index.md) | Follow task decomposition, tool selection, external effects, and recovery. Distinguish a proposed action from an action already executed. |
| [IV. Memory, Knowledge, and Agent Learning](part4/index.md) | Examine state correctness, the validity of durable records, and evidence support individually. See H.1–H.3. |
| [V. Multi-Agent and Environment Interaction Systems](part5/index.md) | Establish role and message boundaries before investigating failed coordination, delayed observations, and confirmation of external facts. |
| [VI. Runtime Engineering and Interaction Infrastructure](part6/index.md) | Compare timing constraints in orchestration, events, interruption, and multimodal interaction. Check which local schema version applies. |
| [VII. Evaluation, Trustworthiness, and Production Governance](part7/index.md) | Start with the task verdict and denominator, then check capacity, reliability, safety, and release responsibility. Examine high-risk slices as well as the mean. |
| [VIII. Applications, Capstone Projects, and Future Directions](part8/index.md) | Compare independent acceptance and professional responsibilities across settings. See H.4–H.5 for studies and standards. |
| [IX. Engineering Practice, Runnable Code, and Testing](part9/index.md) | Inspect actual inputs, assertions, injected faults, and release records. Identify which results come from local simulation and which come from production checks. |
