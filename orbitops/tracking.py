"""MLflow tracking for reproducible local baseline/candidate experiments."""
from __future__ import annotations

import json
from pathlib import Path

import mlflow


def track_run(name: str, params: dict, metrics: dict, report: dict, artifact_dir: Path) -> str:
    artifact_dir.mkdir(parents=True, exist_ok=True)
    report_path = artifact_dir / f"{name}_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    mlflow.set_experiment("orbit-docs-module9")
    with mlflow.start_run(run_name=name) as run:
        mlflow.log_params(params)
        mlflow.log_metrics({k: float(v) for k, v in metrics.items() if isinstance(v, (int, float))})
        mlflow.log_artifact(str(report_path), artifact_path="evaluation")
        return run.info.run_id
