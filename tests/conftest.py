import sqlite3

import pytest


@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE pest_reports (id INTEGER, location TEXT, pest_type TEXT, count INTEGER)"
    )
    conn.executemany(
        "INSERT INTO pest_reports VALUES (?, ?, ?, ?)",
        [
            (1, "Tralee", "rat", 3),
            (2, "Killarney", "mouse", 5),
            (3, "Tralee", "cockroach", 12),
            (4, "O'Brien's Farm", "rat", 1),
        ],
    )
    conn.commit()
    yield conn
    conn.close()
