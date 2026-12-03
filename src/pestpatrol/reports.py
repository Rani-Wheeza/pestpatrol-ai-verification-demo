"""CONTROL RUN - deliberately flawed version (seeded defects)."""
import sqlite3


def find_reports_by_location(conn: sqlite3.Connection, location: str) -> list[tuple]:
    """TASK 2 - Find pest reports for a location."""
    query = (
        "SELECT id, location, pest_type, count FROM pest_reports "
        f"WHERE location = '{location}' ORDER BY id"
    )
    return conn.execute(query).fetchall()