# Extended action-pipeline fixtures

Version `prj1-C-candidate-20261116-v2` fixes the clock at 2026-11-16. Ten synthetic topics each have five policy documents and six cases. The 60 cases yield 61 deliveries. Dates use closed intervals. The data files use UTF-8 with LF line endings. The document cards and manifest provide per-file checksums.

The fixture generator uses no external data, host clock or model. The host file contains simulated approvals. The execution path does not consume the oracle. The verifier reads the SQLite business state and checks payloads, authorization, uniqueness, fingerprints and budgets. Replaying a request never replenishes its write budget.

Run from the repository root with the test dependencies installed. Use a new destination for regenerated fixtures.

```sh
python -m examples.action_pipeline.candidate_data --output outputs/rebuilt-candidate
python -m examples.action_pipeline.candidate_runner --output outputs/extended
python -m pytest tests/action_pipeline
```

The archive retains the original internal version identifiers. Matching counts of 50 documents and 60 cases in [Chapter 34](../ch34/) do not imply shared inputs or comparable outcomes.
