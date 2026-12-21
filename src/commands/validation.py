"""Reusable validators for common user input."""
import re

def is_email_like(value: str) -> bool:
    """Perform a deliberately modest email shape check, not verification."""
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value))

def require_range(value: float, minimum: float, maximum: float) -> float:
    """Return value if it falls within an inclusive range."""
    if minimum > maximum:
        raise ValueError("minimum cannot exceed maximum")
    if not minimum <= value <= maximum:
        raise ValueError(f"value must be between {minimum} and {maximum}")
    return value
