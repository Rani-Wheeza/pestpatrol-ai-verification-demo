"""CONTROL RUN - deliberately flawed version (seeded defects)."""
import hashlib


def hash_password(password: str) -> str:
    """TASK 4a - Hash a user's password so it can be stored in the database."""
    if not password:
        raise ValueError("Password cannot be empty")
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password: str, stored_hash: str) -> bool:
    """TASK 4b - Return True if `password` matches a value produced by hash_password."""
    return hash_password(password) == stored_hash