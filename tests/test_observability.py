from observabilidad.metrics import METRICS


def test_metrics():
    assert "latency_ms" in METRICS
