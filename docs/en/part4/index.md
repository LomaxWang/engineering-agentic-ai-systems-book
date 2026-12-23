# Part IV: Memory, Knowledge, and Agent Learning

An agent working on a task needs its current goal and any unmet conditions. Across tasks it also needs experience and preferences that still apply. Explaining an organizational rule requires access to the relevant version of that rule. Changing future behavior requires evidence that the update helps. These four kinds of information interact, and each has its own source, validity period, and rules for modification.

A policy research and expense request assistant runs through the part as a common example. Chapter 14 establishes the authoritative state of a task. Chapter 15 organizes memory across sessions. Chapter 16 connects knowledge to sources the system can check. Chapter 17 turns failures and feedback into verified changes that can be rolled back. The source, scope, and revocation conditions of a record determine when it can be used again.

## Scope of the four kinds of information

| Chapter | Main question | Objects examined |
| --- | --- | --- |
| [Chapter 14: Agent State, Working Memory, and Context Management](ch14_state_working_memory_context.md) | How can current facts, summaries, and model inputs remain consistent? | State schemas, conditional updates, provenance, and context experiments |
| [Chapter 15: Long-Term Memory and Personalization](ch15_long_term_memory.md) | Which experience can be reused across tasks, and how can it be revoked? | Memory cards, scope, and deletion propagation reports |
| [Chapter 16: Retrieval-Augmented and Knowledge-Driven Agents](ch16_retrieval_knowledge_agents.md) | What material supports the current conclusion? | Document cards, evidence cards, permissions, and question answering evaluation |
| [Chapter 17: Reflection, Self-Correction, and Continuous Adaptation](ch17_reflection_adaptation.md) | How can a system accept a useful update while limiting regressions? | Candidate changes, independent verification, release, and rollback |

## Inputs and outputs

| Interface | Input | Output | Where it is used |
| --- | --- | --- | --- |
| Current task state | Trusted observation, principal, expected version | Current facts with provenance and generation | Chapters 9–13 and 23–24 |
| Memory recall | Tenant, principal, topic, session, time | Scoped records and reasons for selection | Context assembly and personalization |
| Evidence retrieval | Query, principal's scope, effective business time | Document version, passage, quotation, and support status | Chapters 17, 20, 31, and 34 |
| Acceptance of experience | Failure trace, candidate, repair set, and regression holdout set | Acceptance or rejection, release scope, and rollback version | Chapters 26, 30, and 35 |
| Revocation and deletion | Object, principal's authorization, deletion scope | Status of online copies, backup retention, and restore constraints | Appendices C, E, and F |

Resolve identity and applicability before ranking by relevance. Changes to authoritative approvals, permissions, and policies require their own authorized procedures, regardless of what a model proposes. [Appendix C](../appendix_c_schemas.md) describes local schemas and their version boundaries.

## A second request after the policy changes

When the same employee travels again, the system can still find the previous approval receipt, a temporary departure time, and a lodging limit. Each record is genuine and has a different scope. The receipt applies to the previous revision of the request. The departure constraint expired at the end of that session. The lodging limit depends on the new stay date and the policy in force.

If the system uses the old limit, first trace how that value entered the decision. A restored task snapshot might have carried old approval. A profile might have retained the temporary constraint. The retriever might have missed the new clause. The last case specifically calls for investigating retrieval. After a change, verify that historical queries can still find clauses that applied at the time. A fix for the current request should preserve the basis for auditing earlier decisions.
