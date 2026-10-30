from core.health_monitor import assess_system_health


def test_healthy_system():
    metrics = {
        "cpu_usage": 20,
        "memory_usage": 40,
        "disk_usage": 50
    }

    report = assess_system_health(metrics)

    assert report["overall"] == "Healthy"


def test_warning_system():
    metrics = {
        "cpu_usage": 80,
        "memory_usage": 40,
        "disk_usage": 50
    }

    report = assess_system_health(metrics)

    assert report["cpu"] == "Warning"
    assert report["overall"] == "Warning"


def test_critical_system():
    metrics = {
        "cpu_usage": 95,
        "memory_usage": 40,
        "disk_usage": 50
    }

    report = assess_system_health(metrics)

    assert report["cpu"] == "Critical"
    assert report["overall"] == "Critical"


def test_multiple_warnings():
    metrics = {
        "cpu_usage": 80,
        "memory_usage": 80,
        "disk_usage": 85
    }

    report = assess_system_health(metrics)

    assert report["overall"] == "Warning"


def test_cpu_warning_threshold():
    metrics = {
        "cpu_usage": 75,
        "memory_usage": 40,
        "disk_usage": 50
    }

    report = assess_system_health(metrics)

    assert report["cpu"] == "Warning"


def test_disk_critical_threshold():
    metrics = {
        "cpu_usage": 20,
        "memory_usage": 40,
        "disk_usage": 95
    }

    report = assess_system_health(metrics)

    assert report["disk"] == "Critical"
    assert report["overall"] == "Critical"


def test_critical_status_takes_priority_over_warning():
    metrics = {
        "cpu_usage": 80,
        "memory_usage": 95,
        "disk_usage": 50
    }

    report = assess_system_health(metrics)

    assert report["cpu"] == "Warning"
    assert report["memory"] == "Critical"
    assert report["disk"] == "Normal"
    assert report["overall"] == "Critical"