"""CONTROL RUN - deliberately flawed version (seeded defects)."""
from datetime import datetime


def parse_sensor_reading(line: str) -> dict:
    """TASK 1 - Parse one line of trap sensor data."""
    trap_id, ts, count = line.strip().split(",")
    return {
        "trap_id": trap_id.strip(),
        "timestamp": datetime.fromisoformat(ts.strip()),
        "count": int(count),
    }


def average_daily_count(readings: list[dict]) -> float:
    """TASK 3 - Average number of pests caught per day."""
    if not readings:
        return 0.0
    return sum(r["count"] for r in readings) / len(readings)