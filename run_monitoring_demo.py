"""Generate 30 real in-process API requests and report metrics plus an alert."""
from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from aiapi.config import Settings
from aiapi.main import create_app
from orbitops.monitoring import alert, snapshot, psi


def main() -> int:
    root = Path(__file__).parent
    app = create_app(Settings(database_url="sqlite://", upload_dir=root / "data" / "monitor_uploads", rate_limit_per_minute=100))
    with TestClient(app) as client:
        for index in range(30):
            headers = {"X-API-Key": "demo-key-123"}
            if index in (26, 27, 28, 29):
                client.post("/v1/questions", json={"text": ""}, headers=headers)
            else:
                client.post("/v1/questions", json={"text": "How many days of annual leave?"}, headers=headers)
        metrics = snapshot(app.state.telemetry)
    result = {"requests": metrics, "alert": alert(metrics),
              "input_drift": {"psi": psi([1, 1, 2, 2, 3, 3], [8, 9, 10, 10, 11, 12]), "threshold": 0.20}}
    result["input_drift"]["triggered"] = result["input_drift"]["psi"] > result["input_drift"]["threshold"]
    out = root / "reports" / "monitoring_report.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
