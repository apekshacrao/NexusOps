import psutil


def collect_network_interfaces():
    interfaces = psutil.net_if_stats()
    network_interfaces = []

    for name, stats in interfaces.items():
        network_interfaces.append({
            "name": name,
            "is_active": stats.isup,
            "speed_mbps": stats.speed,
            "mtu": stats.mtu
        })

    return network_interfaces


if __name__ == "__main__":
    print(collect_network_interfaces())