"""Run the fixed Orbit Docs golden set and return non-zero when the gate fails."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from aiapi.config import get_settings
from aiapi.providers import MockProvider
from orbitops.evaluation import evaluate_cases, gate_check, load_cases
from aiapi.retrieval import load_passages, search


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="reports/evaluation.json")
    parser.add_argument("--candidate", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).parent
    cases = load_cases(root / "eval" / "golden_cases.jsonl")
    thresholds = json.loads((root / "eval" / "thresholds.json").read_text())
    settings = get_settings()
    if args.candidate:
        settings = settings.model_copy(update={"llm_provider": "candidate", "model_version": "mock-candidate-v2",
                                               "code_version": "module9-candidate-v1.1.0"})
    passages = load_passages(settings.docs_dir)
    provider = __import__("aiapi.providers", fromlist=["build_provider"]).build_provider(settings)
    def answer(question: str) -> str:
        found = search(question, passages)
        return provider.complete(question, found)
    report = evaluate_cases(cases, settings.docs_dir, answer)
    report["candidate"] = args.candidate
    report["thresholds"] = thresholds
    report["passed"], report["failures"] = gate_check(report, thresholds)
    out = root / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"passed": report["passed"], "correctness": report["correctness"],
                      "groundedness": report["groundedness"], "failures": report["failures"]}, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
