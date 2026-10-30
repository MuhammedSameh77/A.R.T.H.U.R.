
from core.config import (
    CPU_WARNING_THRESHOLD,
    CPU_CRITICAL_THRESHOLD,
    MEMORY_WARNING_THRESHOLD,
    MEMORY_CRITICAL_THRESHOLD,
    DISK_WARNING_THRESHOLD,
    DISK_CRITICAL_THRESHOLD,
)


def assess_system_health(metrics):
    health_report = {}

    if metrics["cpu_usage"] >= CPU_CRITICAL_THRESHOLD:
        health_report["cpu"] = "Critical"
    elif metrics["cpu_usage"] >= CPU_WARNING_THRESHOLD:
        health_report["cpu"] = "Warning"
    else:
        health_report["cpu"] = "Normal"

    if metrics["memory_usage"] >= MEMORY_CRITICAL_THRESHOLD:
        health_report["memory"] = "Critical"
    elif metrics["memory_usage"] >= MEMORY_WARNING_THRESHOLD:
        health_report["memory"] = "Warning"
    else:
        health_report["memory"] = "Normal"

    if metrics["disk_usage"] >= DISK_CRITICAL_THRESHOLD:
        health_report["disk"] = "Critical"
    elif metrics["disk_usage"] >= DISK_WARNING_THRESHOLD:
        health_report["disk"] = "Warning"
    else:
        health_report["disk"] = "Normal"

    if "Critical" in health_report.values():
        health_report["overall"] = "Critical"
    elif "Warning" in health_report.values():
        health_report["overall"] = "Warning"
    else:
        health_report["overall"] = "Healthy"

    return health_report
