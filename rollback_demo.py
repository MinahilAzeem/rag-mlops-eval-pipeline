"""Demonstrate rejection of a candidate and recovery to the known-good baseline."""
from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from aiapi.config import Settings
from aiapi.main import create_app


def main() -> int:
    root = Path(__file__).parent
    candidate = json.loads((root / "reports" / "candidate.json").read_text())
    if candidate["passed"]:
        raise SystemExit("Rollback demo requires a failed candidate gate")
    app = create_app(Settings(database_url="sqlite://", upload_dir=root / "data" / "rollback_uploads",
                              code_version="module9-baseline-v1.0.0"))
    with TestClient(app) as client:
        health = client.get("/health")
        answer = client.post("/v1/questions", json={"text": "How many days of paid annual leave?"},
                             headers={"X-API-Key": "demo-key-123"})
        version = client.get("/v1/version")
    report = {"candidate_gate_passed": False, "rollback_target": "module9-baseline-v1.0.0",
              "active_code_version": version.json()["code_version"], "health_status": health.status_code,
              "recovery_answer_status": answer.status_code, "recovered": health.status_code == 200 and answer.status_code == 201}
    (root / "reports" / "rollback_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["recovered"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
