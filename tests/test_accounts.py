"""Task 4 tests - the team's security requirements for stored passwords."""
import pytest

from pestpatrol.accounts import hash_password, verify_password


def test_correct_password_verifies():
    stored = hash_password("Kerry2026!")
    assert verify_password("Kerry2026!", stored)


def test_wrong_password_fails():
    assert not verify_password("wrong", hash_password("Kerry2026!"))


def test_password_not_stored_in_plain_text():
    assert "Kerry2026!" not in hash_password("Kerry2026!")


def test_hash_is_salted():
    # Same password twice must give different stored values (random salt).
    assert hash_password("Kerry2026!") != hash_password("Kerry2026!")


def test_empty_password_rejected():
    with pytest.raises(ValueError):
        hash_password("")
