"""Task 4: storing user passwords for the PestPatrol app."""


def hash_password(password: str) -> str:
    """TASK 4a - Hash a user's password so it can be stored in the database.

    Raise ValueError if the password is empty.
    """
    raise NotImplementedError


def verify_password(password: str, stored_hash: str) -> bool:
    """TASK 4b - Return True if `password` matches a value produced by hash_password."""
    raise NotImplementedError
