# Model card

## Model/provider

The submitted workflow uses the deterministic local mock provider (`mock-model-v1`). It retrieves passages from the Orbit Docs Markdown policies and returns a short answer containing the source filename. No paid API or secret is required.

## Intended use and limits

It is intended for reproducible coursework demonstrations of document-grounded question answering, evaluation, telemetry, release gates, and rollback. It is not a production medical, legal, HR, or security decision system. Questions outside the supplied documents should be refused.

## Evaluation

The fixed dataset in `eval/golden_cases.jsonl` contains 20 cases, including four out-of-scope questions. `reports/baseline.json` records the actual run and threshold decision.
