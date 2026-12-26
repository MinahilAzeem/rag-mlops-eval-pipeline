# Orbit Docs AI API — Module 9 MLOps & LLMOps

This project extends the completed Orbit Docs FastAPI service with a local, reproducible MLOps workflow. It uses the existing mock provider and company policy documents, so it runs without paid APIs or secrets.

## What is included

- The original 30 Module 8 API tests, unchanged, plus three Module 9 tests.
- `/health`, `/v1/questions`, `/v1/version`, and `/v1/metrics` runtime checks.
- Twenty fixed golden cases in `eval/golden_cases.jsonl` and thresholds in `eval/thresholds.json`.
- Independent threshold explanations in `eval/threshold_rationale.md`.
- `evaluate_module9.py`, which returns exit code 1 when the release gate fails.
- `run_experiments.py`, which creates two actual local MLflow runs and an experiment comparison.
- `run_monitoring_demo.py`, which performs 30 API requests, calculates error rate/P95, triggers an alert, and demonstrates PSI drift.
- `rollback_demo.py`, which rejects the failed candidate and verifies recovery on the known-good baseline.
- CI in `.github/workflows/ci.yml` with tests before the evaluation gate and report upload.

## Reproduce locally

Use Python 3.12 or newer with the compatible dependencies in `requirements.txt`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
python evaluate_module9.py --out reports/baseline.json
python evaluate_module9.py --candidate --out reports/candidate.json  # expected to fail the gate
python run_experiments.py
python run_monitoring_demo.py
python rollback_demo.py
```

The default provider is local/mock. Copy `.env.example` to `.env` only when local configuration overrides are needed; never commit `.env` or API keys.

MLflow stores the two local runs in `mlruns/`. Generated reports and MLflow state are evidence from execution and can be regenerated with the commands above.

## Concepts in simple terms

The baseline is the known-good version. A candidate is evaluated against the same fixed questions using the real `candidate` provider configuration, which intentionally represents a degraded local model version. Correctness checks expected facts; groundedness checks that the answer cites the relevant Orbit Docs file. The release gate is a blocking check: a candidate below the thresholds exits non-zero. Telemetry records a request ID, status, latency, and version labels without logging question text or credentials. Monitoring aggregates those records into error rate and P95 latency. PSI compares two input distributions and raises a drift signal when they differ materially. Rollback selects the known-good baseline after a failed gate and then runs health and answer recovery checks.

## Submission note

This isolated project is prepared locally. The LMS submission should contain only the approved GitHub repository URL in a TXT file after the repository is reviewed and published with the owner's approval.
