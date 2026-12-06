
from agent.collectors import collect_system_metrics
from pprint import pprint


def main():
    print("NexusOps Monitoring Agent")
    print("-------------------------")

    system_data = collect_system_metrics()

    pprint(system_data, sort_dicts=False)


if __name__ == "__main__":
    main()
