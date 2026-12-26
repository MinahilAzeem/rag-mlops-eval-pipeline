# Module 9 evidence

These files were captured from actual execution in this isolated project:

- `swagger_ui_module9.png` — live Swagger UI endpoint list.
- `swagger_health_200.png` — live Swagger `GET /health` execution with HTTP 200 and an `X-Request-ID`.
- `mlflow_run_comparison.png` — actual baseline/candidate MLflow run IDs and metrics comparison.
- `release_gate_pass.png` — actual baseline report with `passed: true`.
- `release_gate_fail.png` — actual candidate report with `passed: false` and the threshold failure.
- `monitoring_alert_drift.png` — actual 30-request monitoring, error rate, P95, alert, and PSI drift output.
- `rollback_recovery.png` — actual failed-candidate rollback and recovery checks.

A terminal screenshot cannot be captured reliably by this environment. Run the following command manually from the repository root to reproduce the pytest result in a terminal:

```powershell
& .venv\Scripts\python.exe -m pytest -q
```

Expected result from the audited state: `33 passed` with one existing Starlette/httpx deprecation warning.
