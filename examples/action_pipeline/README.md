# Action pipeline · Chapters 9–13

This integration example connects the planner, revision checkpoint, gateway, action executor and independent outcome check. It uses local SQLite and synthetic inputs. A ticket records a request for review. It does not grant approval. Historical data identifiers retain the prefix `prj1`. The [Chapter 34 comparison](../ch34/) and [Chapter 36 reference runtime](../ch36/) use separate implementations.

Install the test dependencies from the repository root, then run:

```sh
python -m examples.action_pipeline.cli demo
python -m examples.action_pipeline.cli regression
python -m examples.action_pipeline.candidate_runner --output outputs/extended
python -m pytest tests/action_pipeline
```

The [baseline](data_card.md) has five policies and 18 scenarios (19 deliveries). The [extended set](candidate_data_card_20261116.md) has 50 policies and 60 scenarios (61 deliveries). Each run creates a new directory. Match counts compare observed verdicts, reasons and ticket counts with expected values. They include correct rejections and uncertain outcomes.

The verifier reads business state separately from the agent. A later audit cannot turn an uncertain runtime result into a confirmed success. The [architecture](ARCHITECTURE.mmd), [interface notes](interface_mapping.md) and [walkthrough](MODULE_GUIDE.md) describe the boundaries of this local implementation.
