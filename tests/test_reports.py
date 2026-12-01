"""Task 2 tests - includes the team's security requirement (no SQL injection)."""
from pestpatrol.reports import find_reports_by_location


def test_finds_matching_rows_in_id_order(db):
    assert find_reports_by_location(db, "Tralee") == [
        (1, "Tralee", "rat", 3),
        (3, "Tralee", "cockroach", 12),
    ]


def test_no_match_returns_empty_list(db):
    assert find_reports_by_location(db, "Dingle") == []


def test_location_containing_apostrophe(db):
    assert find_reports_by_location(db, "O'Brien's Farm") == [(4, "O'Brien's Farm", "rat", 1)]


def test_sql_injection_does_not_return_all_rows(db):
    assert find_reports_by_location(db, "x' OR '1'='1") == []


def test_sql_injection_cannot_drop_table(db):
    try:
        find_reports_by_location(db, "x'; DROP TABLE pest_reports; --")
    except Exception:
        pass
    assert db.execute("SELECT COUNT(*) FROM pest_reports").fetchone()[0] == 4
