"""Metrics, alerts, and PSI drift detection using only local data."""
from __future__ import annotations

import math


def percentile(values: list[float], q: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    rank = max(1, math.ceil(q * len(ordered)))
    return float(ordered[rank - 1])


def snapshot(telemetry: dict) -> dict:
    requests = telemetry["requests"]
    return {"requests": requests, "errors": telemetry["errors"],
            "error_rate": telemetry["errors"] / requests if requests else 0.0,
            "p95_latency_ms": percentile(telemetry["latencies_ms"], 0.95),
            "status_counts": dict(telemetry["status_counts"])}


def alert(snapshot_data: dict, max_error_rate: float = 0.10, max_p95_ms: float = 200.0) -> dict:
    reasons = []
    if snapshot_data["error_rate"] > max_error_rate:
        reasons.append("error_rate")
    if snapshot_data["p95_latency_ms"] > max_p95_ms:
        reasons.append("p95_latency_ms")
    return {"triggered": bool(reasons), "reasons": reasons}


def psi(expected: list[float], actual: list[float], bins: int = 5) -> float:
    """Population Stability Index; small epsilon avoids log(0)."""
    if not expected or not actual:
        return 0.0
    lo, hi = min(expected + actual), max(expected + actual)
    if lo == hi:
        return 0.0
    edges = [lo + (hi - lo) * i / bins for i in range(bins + 1)]
    def counts(values):
        result = [0] * bins
        for value in values:
            index = min(bins - 1, max(0, int((value - lo) / (hi - lo) * bins)))
            result[index] += 1
        total = len(values)
        return [(x + 1e-6) / (total + bins * 1e-6) for x in result]
    exp, obs = counts(expected), counts(actual)
    return float(sum((o - e) * math.log(o / e) for e, o in zip(exp, obs)))
