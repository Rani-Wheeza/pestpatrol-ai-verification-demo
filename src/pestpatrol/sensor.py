"""Task 1 and Task 3: reading data from pest trap sensors.

HOW TO USE (see README): delete the `raise NotImplementedError` line in a
function and let the AI assistant write the body from the docstring.
Do NOT edit the docstrings - they are the requirements.
"""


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
    - Raise ValueError if any of these rules is broken.
    """
    raise NotImplementedError


def average_daily_count(readings: list[dict]) -> float:
    """TASK 3 - Average number of pests caught per day.

    `readings` is a list of dicts in the format returned by
    parse_sensor_reading. First add up the counts for each calendar day,
    then return the average of those daily totals (only days that have at
    least one reading). Return 0.0 for an empty list.
    """
    raise NotImplementedError
