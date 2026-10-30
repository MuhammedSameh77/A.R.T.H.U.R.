
from core.system_monitor import get_system_metrics
from core.health_monitor import assess_system_health
from core.diagnostic_report import build_diagnostic_report


def run_system_diagnostics():
    metrics = get_system_metrics()
    health = assess_system_health(metrics)
    report = build_diagnostic_report(metrics, health)

    return {
        "system_metrics": metrics,
        "health_assessment": health,
        "diagnostic_report": report
    }
