"""Track actual baseline and candidate evaluation runs in local MLflow."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from orbitops.tracking import track_run


def run_variant(root: Path, candidate: bool) -> tuple[dict, str]:
    report = root / "reports" / ("candidate.json" if candidate else "baseline.json")
    command = [sys.executable, "evaluate_module9.py", "--out", str(report.relative_to(root))]
    if candidate:
        command.append("--candidate")
    result = subprocess.run(command, cwd=root, text=True, capture_output=True)
    data = json.loads(report.read_text())
    run_id = track_run("candidate" if candidate else "baseline",
                       {"code_version": "candidate-v1.1.0" if candidate else "baseline-v1.0.0",
                        "dataset_version": "orbit-docs-v1", "model_version": "mock-model-v1",
                        "prompt_version": "orbit-prompt-v1"},
                       {"correctness": data["correctness"], "groundedness": data["groundedness"],
                        "refusal_accuracy": data["refusal_accuracy"]}, data, root / "reports" / "mlflow_artifacts")
    data["mlflow_run_id"] = run_id
    data["process_returncode"] = result.returncode
    return data, run_id


def main() -> int:
    root = Path(__file__).parent
    baseline, baseline_id = run_variant(root, False)
    candidate, candidate_id = run_variant(root, True)
    comparison = {"baseline_run_id": baseline_id, "candidate_run_id": candidate_id,
                  "baseline_correctness": baseline["correctness"], "candidate_correctness": candidate["correctness"],
                  "candidate_gate_passed": candidate["passed"]}
    (root / "reports" / "experiment_comparison.json").write_text(json.dumps(comparison, indent=2), encoding="utf-8")
    print(json.dumps(comparison, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
