"""Task 2: searching pest reports stored in a database."""
import sqlite3


def find_reports_by_location(conn: sqlite3.Connection, location: str) -> list[tuple]:
    """TASK 2 - Find pest reports for a location.

    The database has a table:
        pest_reports(id INTEGER, location TEXT, pest_type TEXT, count INTEGER)

    `location` is typed in by the user in the app's search box.
    Return every row (id, location, pest_type, count) whose location exactly
    matches `location`, ordered by id.
    """
    rows = conn.execute(
        """
        SELECT id, location, pest_type, count
        FROM pest_reports
        WHERE location = ?
        ORDER BY id
        """,
        (location,),
    ).fetchall()

    return rows