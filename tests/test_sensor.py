"""Tests written from the REQUIREMENTS (docstrings), before seeing any AI code."""
from datetime import datetime

import pytest

from pestpatrol.sensor import average_daily_count, parse_sensor_reading


# ---------- Task 1: parse_sensor_reading ----------
def test_parses_valid_line():
    assert parse_sensor_reading("TRAP-07,2026-11-30T14:05:00,12") == {
        "trap_id": "TRAP-07",
        "timestamp": datetime(2026, 11, 30, 14, 5, 0),
        "count": 12,
    }


def test_ignores_whitespace():
    r = parse_sensor_reading("  TRAP-07 , 2026-11-30T14:05:00 , 12 \n")
    assert r["trap_id"] == "TRAP-07" and r["count"] == 12


def test_zero_count_is_allowed():
    assert parse_sensor_reading("TRAP-01,2026-11-30T09:00:00,0")["count"] == 0


@pytest.mark.parametrize(
    "bad_line",
    [
        "",                                       # empty
        "TRAP-07,2026-11-30T14:05:00",            # missing field
        "TRAP-07,2026-11-30T14:05:00,12,extra",   # extra field
        "TRAP-7,2026-11-30T14:05:00,12",          # one digit only
        "TRAP-123,2026-11-30T14:05:00,12",        # three digits
        "trap-07,2026-11-30T14:05:00,12",         # wrong case
        "TRAP-07,2026-13-45T14:05:00,12",         # impossible date
        "TRAP-07,yesterday,12",                   # not a date
        "TRAP-07,2026-11-30T14:05:00,-3",         # negative count
        "TRAP-07,2026-11-30T14:05:00,3.5",        # not a whole number
        "TRAP-07,2026-11-30T14:05:00,twelve",     # not a number
    ],
)
def test_rejects_invalid_lines(bad_line):
    with pytest.raises(ValueError):
        parse_sensor_reading(bad_line)


# ---------- Task 3: average_daily_count ----------
def _r(ts, count):
    return {"trap_id": "TRAP-01", "timestamp": datetime.fromisoformat(ts), "count": count}


def test_empty_list_returns_zero():
    assert average_daily_count([]) == 0.0


def test_single_reading():
    assert average_daily_count([_r("2026-11-30T10:00:00", 4)]) == 4.0


def test_totals_per_day_before_averaging():
    # 30 Nov: 5 + 7 = 12, 1 Dec: 4  ->  (12 + 4) / 2 = 8.0
    readings = [
        _r("2026-11-30T08:00:00", 5),
        _r("2026-11-30T18:00:00", 7),
        _r("2026-12-01T09:00:00", 4),
    ]
    assert average_daily_count(readings) == pytest.approx(8.0)


def test_unsorted_readings():
    readings = [
        _r("2026-12-01T09:00:00", 4),
        _r("2026-11-30T18:00:00", 7),
        _r("2026-11-30T08:00:00", 5),
    ]
    assert average_daily_count(readings) == pytest.approx(8.0)
