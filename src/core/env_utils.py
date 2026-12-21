"""Environment variable helpers."""

from __future__ import annotations

import os
from typing import Optional


def get_env(key: str, default: Optional[str] = None) -> Optional[str]:
    """Return environment variable or default."""
    return os.environ.get(key, default)


def require_env(key: str) -> str:
    """Return environment variable or raise KeyError."""
    value = os.environ.get(key)
    if value is None:
        raise KeyError(f"required environment variable not set: {key}")
    return value


def get_bool(key: str, default: bool = False) -> bool:
    """Parse environment variable as boolean."""
    raw = os.environ.get(key)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def get_int(key: str, default: Optional[int] = None) -> Optional[int]:
    """Parse environment variable as integer."""
    raw = os.environ.get(key)
    if raw is None:
        return default
    return int(raw)


def get_float(key: str, default: Optional[float] = None) -> Optional[float]:
    """Parse environment variable as float."""
    raw = os.environ.get(key)
    if raw is None:
        return default
    return float(raw)


def set_env(key: str, value: str) -> None:
    """Set an environment variable in the current process."""
    os.environ[key] = value


def unset_env(key: str) -> None:
    """Remove an environment variable if present."""
    os.environ.pop(key, None)
