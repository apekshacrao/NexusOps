import psutil
import time
import socket
from datetime import datetime, timezone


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

def collect_process_metrics():
    processes = []

    for process in psutil.process_iter(
        ['pid', 'name', 'memory_percent']
    ):
        try:
            info = process.info

            if info['memory_percent'] is None:
                continue

            processes.append({
                "pid": info['pid'],
                "name": info['name'],
                "memory_pct": round(info['memory_percent'], 2)
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p['memory_pct'],
        reverse=True
    )

    return processes[:5]



def collect_process_cpu_metrics():
    processes = []
    tracked_processes = []

    logical_cores = psutil.cpu_count(logical=True) or 1

    for process in psutil.process_iter():
        try:
            if process.pid == 0:
                continue

            process.cpu_percent(interval=None)
            tracked_processes.append(process)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    time.sleep(1)

    for process in tracked_processes:
        try:
            cpu_usage = process.cpu_percent(interval=None)

            processes.append({
                "pid": process.pid,
                "name": process.name(),
                "cpu_pct": round(cpu_usage / logical_cores, 2)
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p['cpu_pct'],
        reverse=True
    )

    return processes[:5]


def collect_system_metrics():
    system_metrics = {
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "cpu": collect_cpu_metrics(),
        "ram": collect_ram_metrics(),
        "disk": collect_disk_metrics(),
        "processes": {
            "top_ram": collect_process_metrics(),
            "top_cpu": collect_process_cpu_metrics()
        }
    }

    return system_metrics

