import psutil
import socket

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

def collect_ip_addresses():
    interfaces = psutil.net_if_addrs()
    ip_addresses = []

    for name, addresses in interfaces.items():
        for address in addresses:

            if address.family == socket.AF_INET:
                ip_type = "IPv4"

            elif address.family == socket.AF_INET6:
                ip_type = "IPv6"

            else:
                continue

            ip_addresses.append({
                "interface": name,
                "type": ip_type,
                "ip_address": address.address,
                "subnet_mask": address.netmask
            })
            

    return ip_addresses


if __name__ == "__main__":
    print(collect_network_interfaces())
    print(collect_ip_addresses())