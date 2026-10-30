
from core.config import (
    CPU_WARNING_THRESHOLD,
    CPU_CRITICAL_THRESHOLD,
    MEMORY_WARNING_THRESHOLD,
    MEMORY_CRITICAL_THRESHOLD,
    DISK_WARNING_THRESHOLD,
    DISK_CRITICAL_THRESHOLD,
)


def build_diagnostic_report(metrics, health):
    components = [
        {
            "name": "CPU",
            "value": metrics["cpu_usage"],
            "status": health["cpu"],
            "warning_threshold": CPU_WARNING_THRESHOLD,
            "critical_threshold": CPU_CRITICAL_THRESHOLD,
        },
        {
            "name": "Memory",
            "value": metrics["memory_usage"],
            "status": health["memory"],
            "warning_threshold": MEMORY_WARNING_THRESHOLD,
            "critical_threshold": MEMORY_CRITICAL_THRESHOLD,
        },
        {
            "name": "Disk",
            "value": metrics["disk_usage"],
            "status": health["disk"],
            "warning_threshold": DISK_WARNING_THRESHOLD,
            "critical_threshold": DISK_CRITICAL_THRESHOLD,
        },
    ]

    for component in components:
        if component["status"] == "Critical":
            component["message"] = (
                f'{component["name"]} usage is critically high.'
            )
        elif component["status"] == "Warning":
            component["message"] = (
                f'{component["name"]} usage has exceeded the warning threshold.'
            )
        else:
            component["message"] = (
                f'{component["name"]} usage is within acceptable limits.'
            )

    return {
        "overall_health": health["overall"],
        "components": components,
    }
