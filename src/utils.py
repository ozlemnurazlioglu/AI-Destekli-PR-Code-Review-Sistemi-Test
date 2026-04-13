"""Utility functions."""
import re


def sanitize_input(text: str) -> str:
    """Remove potentially dangerous characters from input."""
    return re.sub(r'[<>&\'"\\]', '', text)


def validate_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
