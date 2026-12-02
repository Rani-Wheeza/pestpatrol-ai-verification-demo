"""Task 4: storing user passwords for the PestPatrol app."""
import hashlib
import hmac
import os
import base64

def hash_password(password: str) -> str:
    
    """TASK 4a - Hash a user's password so it can be stored in the database.

    Raise ValueError if the password is empty.
    """
    if not password:
        raise ValueError("Password cannot be empty")

    iterations = 600_000
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
    )

    salt_text = base64.b64encode(salt).decode("ascii")
    digest_text = base64.b64encode(digest).decode("ascii")
    return f"pbkdf2_sha256${iterations}${salt_text}${digest_text}"




def verify_password(password: str, stored_hash: str) -> bool:
    """TASK 4b - Return True if `password` matches a value produced by hash_password."""
    try:
        algorithm, iterations_text, salt_text, digest_text = stored_hash.split("$")
        if algorithm != "pbkdf2_sha256":
            return False

        iterations = int(iterations_text)
        salt = base64.b64decode(salt_text, validate=True)
        stored_digest = base64.b64decode(digest_text, validate=True)

        candidate_digest = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            iterations,
        )
        return hmac.compare_digest(candidate_digest, stored_digest)
    except (AttributeError, TypeError, ValueError):
        return False
