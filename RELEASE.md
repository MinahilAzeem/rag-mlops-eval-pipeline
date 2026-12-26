# Release notes

## v1.0.0 — Module 9 baseline

- Known-good Orbit Docs mock-provider API.
- Twenty-case document-grounded evaluation gate passes at the configured thresholds.
- MLflow baseline and candidate runs are tracked locally.

## Candidate and rollback evidence

The intentionally regressed candidate is recorded in `reports/candidate.json` and fails the correctness gate. `rollback_demo.py` activates the known-good baseline metadata and verifies `/health` plus a document-grounded question response.
