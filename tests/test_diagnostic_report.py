
from core.diagnostic_report import build_diagnostic_report


def test_build_diagnostic_report():
    metrics = {
        "cpu_usage": 20,
        "memory_usage": 40,
        "disk_usage": 50
    }

    health = {
        "cpu": "Normal",
        "memory": "Normal",
        "disk": "Normal",
        "overall": "Healthy"
    }

    report = build_diagnostic_report(metrics, health)

    assert report["overall_health"] == "Healthy"
    assert len(report["components"]) == 3


def test_report_contains_component_details():
    metrics = {
        "cpu_usage": 20,
        "memory_usage": 40,
        "disk_usage": 50
    }

    health = {
        "cpu": "Normal",
        "memory": "Normal",
        "disk": "Normal",
        "overall": "Healthy"
    }

    report = build_diagnostic_report(metrics, health)

    cpu = report["components"][0]

    assert cpu["name"] == "CPU"
    assert cpu["value"] == 20
    assert cpu["status"] == "Normal"
    assert "message" in cpu
    assert "warning_threshold" in cpu
    assert "critical_threshold" in cpu


def test_warning_component_has_warning_message():
    metrics = {
        "cpu_usage": 80,
        "memory_usage": 40,
        "disk_usage": 50
    }

    health = {
        "cpu": "Warning",
        "memory": "Normal",
        "disk": "Normal",
        "overall": "Warning"
    }

    report = build_diagnostic_report(metrics, health)

    cpu = report["components"][0]

    assert cpu["status"] == "Warning"
    assert "exceeded" in cpu["message"]


def test_critical_component_has_critical_message():
    metrics = {
        "cpu_usage": 95,
        "memory_usage": 40,
        "disk_usage": 50
    }

    health = {
        "cpu": "Critical",
        "memory": "Normal",
        "disk": "Normal",
        "overall": "Critical"
    }

    report = build_diagnostic_report(metrics, health)

    cpu = report["components"][0]

    assert cpu["status"] == "Critical"
    assert "critically high" in cpu["message"]