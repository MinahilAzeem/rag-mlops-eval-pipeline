"""Focused Module 9 tests for gate, telemetry, and drift behavior."""
from orbitops.evaluation import gate_check
from orbitops.monitoring import alert, percentile, psi


def test_release_gate_passes_and_blocks():
    thresholds = {"correctness": 0.9, "groundedness": 0.9}
    assert gate_check({"correctness": 0.95, "groundedness": 0.95}, thresholds)[0]
    passed, failures = gate_check({"correctness": 0.80, "groundedness": 0.95}, thresholds)
    assert not passed and "correctness" in failures[0]


def test_monitoring_alert_and_percentile():
    assert percentile([1, 2, 3, 4], 0.95) == 4
    assert alert({"error_rate": 0.2, "p95_latency_ms": 10})["triggered"]


def test_psi_detects_shift():
    assert psi([1, 1, 2, 2, 3], [8, 9, 10, 11, 12]) > 0.2
