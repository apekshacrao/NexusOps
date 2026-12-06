import json

from agent.collectors import (
    collect_cpu_metrics,
    collect_ram_metrics,
    collect_disk_metrics,
    collect_process_metrics,
    collect_process_cpu_metrics,
    collect_system_metrics
)

def test_cpu_metrics():
    data = collect_cpu_metrics()

    assert "cpu_pct" in data
    assert "physical_cores" in data
    assert "logical_cores" in data

    assert 0 <= data["cpu_pct"] <= 100
    assert data["physical_cores"] > 0
    assert data["logical_cores"] >= data["physical_cores"]


def test_ram_metrics():
    data = collect_ram_metrics()

    assert "total_gb" in data
    assert "used_gb" in data
    assert "available_gb" in data
    assert "ram_pct" in data

    assert data["total_gb"] > 0
    assert 0 <= data["used_gb"] <= data["total_gb"]
    assert 0 <= data["available_gb"] <= data["total_gb"]
    assert 0 <= data["ram_pct"] <= 100


def test_disk_metrics():
    data = collect_disk_metrics()

    assert "total_gb" in data
    assert "used_gb" in data
    assert "free_gb" in data
    assert "disk_pct" in data

    assert data["total_gb"] > 0
    assert 0 <= data["used_gb"] <= data["total_gb"]
    assert 0 <= data["free_gb"] <= data["total_gb"]
    assert 0 <= data["disk_pct"] <= 100


def test_process_ram_metrics():
    data = collect_process_metrics()

    assert isinstance(data, list)
    assert 0 < len(data) <= 5

    for process in data:
        assert "pid" in process
        assert "name" in process
        assert "memory_pct" in process
        assert 0 <= process["memory_pct"] <= 100

    values = [p["memory_pct"] for p in data]
    assert values == sorted(values, reverse=True)


def test_process_cpu_metrics():
    data = collect_process_cpu_metrics()

    assert isinstance(data, list)
    assert 0 < len(data) <= 5

    for process in data:
        assert "pid" in process
        assert "name" in process
        assert "cpu_pct" in process

        assert process["pid"] != 0
        assert 0 <= process["cpu_pct"] <= 100

    values = [p["cpu_pct"] for p in data]
    assert values == sorted(values, reverse=True)


def test_system_metrics():
    data = collect_system_metrics()

    assert isinstance(data, dict)

    required_keys = [
        "hostname",
        "timestamp",
        "cpu",
        "ram",
        "disk",
        "processes"
    ]

    for key in required_keys:
        assert key in data

    assert "top_ram" in data["processes"]
    assert "top_cpu" in data["processes"]


def test_json_serialization():
    data = collect_system_metrics()

    json_data = json.dumps(data)
    restored_data = json.loads(json_data)

    assert isinstance(json_data, str)
    assert restored_data == data
