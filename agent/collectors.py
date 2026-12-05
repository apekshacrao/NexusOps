import psutil


def collect_cpu_metrics():
    cpu_metrics = {
        "cpu_pct": psutil.cpu_percent(interval=1),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True)
    }

    return cpu_metrics


def collect_ram_metrics():
    memory = psutil.virtual_memory()

    ram_metrics = {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "ram_pct": memory.percent
    }

    return ram_metrics


def collect_disk_metrics():
    disk = psutil.disk_usage("C:\\")

    disk_metrics = {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "disk_pct": disk.percent
    }

    return disk_metrics
