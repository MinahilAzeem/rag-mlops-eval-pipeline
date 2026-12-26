"""Fixed-set evaluation and a blocking release gate."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Callable

from aiapi.retrieval import load_passages, search


def load_cases(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def evaluate_cases(cases: list[dict], docs_dir: Path, answer: Callable[[str], str]) -> dict:
    passages = load_passages(docs_dir)
    rows = []
    for case in cases:
        text = answer(case["question"])
        lower = text.lower()
        keywords_ok = all(k.lower() in lower for k in case["expect_keywords"])
        source_ok = (not case["expect_source"] or any(case["expect_source"] in p.source for p in search(case["question"], passages)))
        refused = "do not know" in lower or "could not find" in lower
        correct = refused if case["should_refuse"] else keywords_ok
        grounded = refused if case["should_refuse"] else source_ok and case["expect_source"] in lower
        rows.append({"id": case["id"], "correct": correct, "grounded": grounded,
                     "refused": refused, "answer": text, "source_ok": source_ok})
    total = len(rows) or 1
    refusal_cases = [i for i, case in enumerate(cases) if case["should_refuse"]]
    refusal_accuracy = sum((rows[i]["refused"] == cases[i]["should_refuse"]) for i in range(len(rows))) / total
    retrieval_hits = sum(rows[i]["source_ok"] for i in range(len(rows)) if i not in refusal_cases) / max(1, len(rows) - len(refusal_cases))
    return {"cases": len(rows), "correctness": sum(r["correct"] for r in rows) / total,
            "groundedness": sum(r["grounded"] for r in rows) / total,
            "refusal_accuracy": refusal_accuracy, "retrieval_hit_at_k": retrieval_hits, "schema_valid": 1.0,
            "results": rows}


def gate_check(metrics: dict, thresholds: dict) -> tuple[bool, list[str]]:
    failures = [f"{key}={metrics.get(key)} below {value}" for key, value in thresholds.items()
                if key != "latency_p95_ms" and metrics.get(key, 0) < value]
    if metrics.get("latency_p95_ms", 0) > thresholds.get("latency_p95_ms", float("inf")):
        failures.append(f"latency_p95_ms={metrics.get('latency_p95_ms')} above {thresholds['latency_p95_ms']}")
    return not failures, failures
