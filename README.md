# Orbit Docs AI API — MLOps & LLMOps Reference Service

A production-style FastAPI reference service for document-grounded question answering, with reproducible local evaluation, MLflow tracking, release gates, telemetry, drift detection, CI, and rollback. The default provider is deterministic and local, so no paid API or secret is required.

## Architecture

`aiapi/` contains the FastAPI application, authentication, document retrieval, and provider abstraction. `orbitops/` contains evaluation, MLflow tracking, monitoring, alerting, and drift calculations. `data/docs/` is the document corpus. `eval/` contains the fixed golden cases and predeclared thresholds. `reports/` and `evidence/` contain generated audit outputs and screenshots.

## Included evidence

- The original 30 API tests, unchanged, plus three focused MLOps tests.
- Health, question-answering, version, metrics, and validation behavior.
- Twenty fixed document-grounded golden cases with correctness and groundedness metrics.
- A deterministic baseline and a genuine degraded candidate provider.
- Two MLflow runs with parameters, metrics, artifacts, model/prompt versions, and SHA-256 fingerprints.
- A release gate that exits non-zero for the failing candidate.
- Thirty-request monitoring evidence with error rate, P95 latency, alert output, and PSI input drift.
- Rollback evidence showing recovery on the known-good baseline.

## Reproduce locally

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ruff check .
python -m pytest -q
python evaluate.py --out reports/baseline.json
python evaluate.py --candidate --out reports/candidate.json  # expected exit code 1
python run_experiments.py
python run_monitoring_demo.py
python rollback_demo.py
```

### macOS/Linux or other terminals

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m ruff check .
python -m pytest -q
python evaluate.py --out reports/baseline.json
python evaluate.py --candidate --out reports/candidate.json
python run_experiments.py
python run_monitoring_demo.py
python rollback_demo.py
```

Run the API with `python -m uvicorn aiapi.main:app --host 127.0.0.1 --port 8000`. Open `/docs` for Swagger UI. To inspect MLflow after running the experiment script, use `python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns` and open `http://127.0.0.1:5000`.

The SQLite tracking database and application databases are local runtime state and are intentionally ignored by Git. Reports and MLflow artifacts can be regenerated with the commands above. Copy `.env.example` to `.env` only for local overrides; never commit `.env` or real credentials.

## Quality rules and sample results

The thresholds are fixed before evaluation in `eval/thresholds.json` and justified in `eval/threshold_rationale.md`. The audited baseline passes with correctness `0.90` and groundedness `0.95`. The genuine candidate scores correctness `0.80`, so the same gate rejects it with exit code `1`. The monitoring simulation records 30 requests, 4 validation errors, an error rate of `0.1333`, P95 latency, a triggered alert, and PSI drift above the `0.2` threshold.

The CI security audit currently reports an upstream `pillow==13.0.0` CVE for which no patched release is available to the resolver. The check remains strict and is not suppressed; update the pin when the upstream fix is published.

## License and release

See `RELEASE_NOTES.md` for the release history and `MODEL_CARD.md` for provider and evaluation limitations.
