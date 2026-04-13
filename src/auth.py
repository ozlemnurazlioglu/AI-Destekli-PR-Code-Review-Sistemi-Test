"""Authentication module."""
import os
import hashlib


def hash_password(password: str) -> str:
    """Hash a password using PBKDF2 with a random salt."""
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt.hex() + key.hex()


def verify_password(stored: str, provided: str) -> bool:
    """Verify a password against its stored hash."""
    salt = bytes.fromhex(stored[:64])
    stored_key = bytes.fromhex(stored[64:])
    new_key = hashlib.pbkdf2_hmac('sha256', provided.encode(), salt, 100000)
    return new_key == stored_key
