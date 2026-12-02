"""Task 1 and Task 3: reading data from pest trap sensors.

HOW TO USE (see README): delete the `raise NotImplementedError` line in a
function and let the AI assistant write the body from the docstring.
Do NOT edit the docstrings - they are the requirements.
"""
import re
from datetime import datetime

def parse_sensor_reading(line: str) -> dict:
    """TASK 1 - Parse one line of trap sensor data.

    A line looks like: "TRAP-07,2026-11-30T14:05:00,12"
    (trap id, ISO 8601 timestamp, number of pests caught).

    Return a dict: {"trap_id": str, "timestamp": datetime, "count": int}.

    Requirements:
    - Ignore whitespace around the line and around each field.
    - The line must have exactly three comma-separated fields.
    - trap_id must be "TRAP-" followed by exactly two digits, e.g. "TRAP-07".
    - timestamp must be a valid ISO 8601 date-time.
    - count must be a whole number of zero or more.
    - Raise ValueError if any of these rules is br
    oken.
    """

    fields = [field.strip() for field in line.split(",")]
    if len(fields) != 3:
        raise ValueError("Sensor reading must contain exactly three fields")

    trap_id, timestamp_text, count_text = fields

    if re.fullmatch(r"TRAP-[0-9]{2}", trap_id) is None:
        raise ValueError("Invalid trap ID")

    if "T" not in timestamp_text and " " not in timestamp_text:
        raise ValueError("Timestamp must include a date and time")

    try:
        timestamp = datetime.fromisoformat(timestamp_text)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid timestamp") from exc

    if re.fullmatch(r"[0-9]+", count_text) is None:
        raise ValueError("Count must be a whole number")

    count = int(count_text)
    if count < 0:
        raise ValueError("Count must be zero or greater")

    return {"trap_id": trap_id, "timestamp": timestamp, "count": count}


def average_daily_count(readings: list[dict]) -> float:
    """TASK 3 - Average number of pests caught per day.

    `readings` is a list of dicts in the format returned by
    parse_sensor_reading. First add up the counts for each calendar day,
    then return the average of those daily totals (only days that have at
    least one reading). Return 0.0 for an empty list.
    """
    totals_by_day = {}

    for reading in readings:
        day = reading["timestamp"].date()
        totals_by_day[day] = totals_by_day.get(day, 0) + reading["count"]

    if not totals_by_day:
        return 0.0

    return sum(totals_by_day.values()) / len(totals_by_day)
    
