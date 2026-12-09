import psutil
import time
import httpx
import socket

def check_tcp_connectivity(host, port):
    start_time = time.monotonic()

    try:
        with socket.create_connection(
            (host, port), timeout=3
        ):
            elapsed_time = time.monotonic() - start_time

            return {
                "host": host,
                "port": port,
                "reachable": True,
                "connection_time_ms": round(
                    elapsed_time * 1000, 2
                ),
                "error": None
            }

    except OSError as error:
        return {
            "host": host,
            "port": port,
            "reachable": False,
            "connection_time_ms": None,
            "error": str(error)
        }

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

def collect_network_traffic():
    traffic = psutil.net_io_counters()

    network_traffic = {
        "sent_mb": round(traffic.bytes_sent / (1024 ** 2), 2),
        "received_mb": round(traffic.bytes_recv / (1024 ** 2), 2),
        "packets_sent": traffic.packets_sent,
        "packets_received": traffic.packets_recv,
        "errors_in": traffic.errin,
        "errors_out": traffic.errout,
        "dropped_in": traffic.dropin,
        "dropped_out": traffic.dropout
    }

    return network_traffic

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
def collect_network_speed():
    before = psutil.net_io_counters()
    start_time = time.monotonic()

    time.sleep(1)

    after = psutil.net_io_counters()
    elapsed_time = time.monotonic() - start_time

    upload_speed = (
        after.bytes_sent - before.bytes_sent
    ) / elapsed_time

    download_speed = (
        after.bytes_recv - before.bytes_recv
    ) / elapsed_time

    return {
        "upload_kib_per_sec": round(upload_speed / 1024, 2),
        "download_kib_per_sec": round(download_speed / 1024, 2)
    }

def check_http_availability(url):
    start_time = time.monotonic()

    try:
        response = httpx.get(
            url,
            timeout=5,
            follow_redirects=True
        )

        elapsed_time = time.monotonic() - start_time

        return {
            "url": url,
            "available": response.is_success,
            "status_code": response.status_code,
            "response_time_ms": round(
                elapsed_time * 1000, 2
            ),
            "error": None
        }

    except httpx.RequestError as error:
        return {
            "url": url,
            "available": False,
            "status_code": None,
            "response_time_ms": None,
            "error": str(error)
        }

if __name__ == "__main__":
    print(collect_network_interfaces())
    print(collect_ip_addresses())
    print(collect_network_traffic())
    print(collect_network_speed())
    print(check_tcp_connectivity("example.com", 443))
    print(check_http_availability("https://example.com"))