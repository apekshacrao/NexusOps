
from agent.collectors import collect_cpu_metrics


def main():
    print("NexusOps Monitoring Agent")
    print("-------------------------")

    cpu_data = collect_cpu_metrics()

    print(f"CPU Usage: {cpu_data['cpu_pct']}%")
    print(f"Physical Cores: {cpu_data['physical_cores']}")
    print(f"Logical Cores: {cpu_data['logical_cores']}")


if __name__ == "__main__":
    main()
