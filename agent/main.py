
from agent.collectors import (
    collect_cpu_metrics,
    collect_ram_metrics,
    collect_disk_metrics
)


def main():
    print("NexusOps Monitoring Agent")
    print("-------------------------")

    cpu_data = collect_cpu_metrics()
    ram_data = collect_ram_metrics()
    disk_data = collect_disk_metrics()

    print("\nCPU Monitoring")
    print(f"CPU Usage: {cpu_data['cpu_pct']}%")
    print(f"Physical Cores: {cpu_data['physical_cores']}")
    print(f"Logical Cores: {cpu_data['logical_cores']}")

    print("\nRAM Monitoring")
    print(f"Total RAM: {ram_data['total_gb']} GB")
    print(f"Used RAM: {ram_data['used_gb']} GB")
    print(f"Available RAM: {ram_data['available_gb']} GB")
    print(f"RAM Usage: {ram_data['ram_pct']}%")

    print("\nDisk Monitoring")
    print(f"Total Disk: {disk_data['total_gb']} GB")
    print(f"Used Disk: {disk_data['used_gb']} GB")
    print(f"Free Disk: {disk_data['free_gb']} GB")
    print(f"Disk Usage: {disk_data['disk_pct']}%")


if __name__ == "__main__":
    main()
