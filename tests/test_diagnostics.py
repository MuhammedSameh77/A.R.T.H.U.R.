from core.diagnostics import run_system_diagnostics


def test_run_system_diagnostics_returns_metrics_and_health():
    report = run_system_diagnostics()

    assert "system_metrics" in report
    assert "health_assessment" in report


def test_system_metrics_contain_required_fields():
    report = run_system_diagnostics()
    metrics = report["system_metrics"]

    assert "cpu_usage" in metrics
    assert "memory_usage" in metrics
    assert "disk_usage" in metrics
    assert "operating_system" in metrics


def test_health_assessment_contains_required_fields():
    report = run_system_diagnostics()
    health = report["health_assessment"]

    assert "cpu" in health
    assert "memory" in health
    assert "disk" in health
    assert "overall" in health


def test_overall_health_has_valid_status():
    report = run_system_diagnostics()
    overall = report["health_assessment"]["overall"]

    assert overall in ["Healthy", "Warning", "Critical"]


def test_diagnostic_report_matches_health_assessment():
    report = run_system_diagnostics()

    assert (
        report["diagnostic_report"]["overall_health"]
        == report["health_assessment"]["overall"]
    )