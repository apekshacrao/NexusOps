import psutil


def collect_cpu_metrics():
    cpu_metrics = {
        "cpu_pct": psutil.cpu_percent(interval=1),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True)
    }

    return cpu_metrics