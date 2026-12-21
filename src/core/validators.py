"""Common validation helpers."""

from __future__ import annotations

import re
from typing import Any, Iterable

from .errors import ValidationError


_EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
_UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)


def require_non_empty(value: str, name: str = "value") -> str:
    """Ensure string is not empty or whitespace-only."""
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{name} must be a non-empty string")
    return value


def require_type(value: Any, expected: type | tuple[type, ...], name: str = "value") -> Any:
    """Ensure value is of the expected type."""
    if not isinstance(value, expected):
        raise ValidationError(f"{name} must be of type {expected}, got {type(value)}")
    return value


def require_in_range(
    value: int | float,
    low: int | float,
    high: int | float,
    name: str = "value",
) -> int | float:
    """Ensure numeric value lies within [low, high]."""
    if not (low <= value <= high):
        raise ValidationError(f"{name} must be between {low} and {high}")
    return value


def require_one_of(value: Any, choices: Iterable[Any], name: str = "value") -> Any:
    """Ensure value is one of the allowed choices."""
    choices = list(choices)
    if value not in choices:
        raise ValidationError(f"{name} must be one of {choices}")
    return value


def is_email(value: str) -> bool:
    """Return True if value looks like an email address."""
    return bool(_EMAIL_RE.match(value))


def is_uuid(value: str) -> bool:
    """Return True if value looks like a UUID."""
    return bool(_UUID_RE.match(value))


def require_email(value: str, name: str = "email") -> str:
    """Validate and return an email address."""
    if not is_email(value):
        raise ValidationError(f"{name} is not a valid email")
    return value
