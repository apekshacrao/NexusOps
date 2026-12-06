
import json
import time
from agent.collectors import collect_system_metrics

MONITORING_INTERVAL = 10


def main():
    print("NexusOps Monitoring Agent Started")
    print("Press Ctrl+C to stop monitoring\n")

    try:
        while True:
            start_time = time.monotonic()

            system_data = collect_system_metrics()

            json_data = json.dumps(system_data, indent=4)

            print(json_data)
            print("-" * 50)

            elapsed_time = time.monotonic() - start_time

            time.sleep(max(0, MONITORING_INTERVAL - elapsed_time))

    except KeyboardInterrupt:
        print("\nNexusOps Monitoring Agent Stopped Safely")


if __name__ == "__main__":
    main()
