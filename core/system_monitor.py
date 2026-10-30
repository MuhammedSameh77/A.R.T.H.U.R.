
import psutil
import platform


def get_system_metrics():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return {
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": memory.percent,
        "memory_available_gb": round(memory.available / (1024 ** 3), 2),
        "disk_usage": disk.percent,
        "disk_free_gb": round(disk.free / (1024 ** 3), 2),
        "operating_system": platform.system(),
        "processor": platform.processor()
    }
