from core.system_monitor import get_system_metrics
from core.health_monitor import assess_system_health


def run_system_diagnostics():
    metrics = get_system_metrics()
    health = assess_system_health(metrics)

    return {
        "system_metrics": metrics,
        "health_assessment": health
    }