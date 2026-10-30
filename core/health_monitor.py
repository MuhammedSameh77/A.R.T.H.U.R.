def assess_system_health(metrics):
    health_report = {}

    if metrics["cpu_usage"] >= 90:
        health_report["cpu"] = "Critical"
    elif metrics["cpu_usage"] >= 75:
        health_report["cpu"] = "Warning"
    else:
        health_report["cpu"] = "Normal"

    if metrics["memory_usage"] >= 90:
        health_report["memory"] = "Critical"
    elif metrics["memory_usage"] >= 75:
        health_report["memory"] = "Warning"
    else:
        health_report["memory"] = "Normal"

    if metrics["disk_usage"] >= 95:
        health_report["disk"] = "Critical"
    elif metrics["disk_usage"] >= 80:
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