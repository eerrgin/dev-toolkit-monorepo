"""Environment variable access with explicit conversion and defaults."""
import os
from collections.abc import Callable
from typing import TypeVar
T = TypeVar("T")

def get_env(name: str, default: T | None = None, cast: Callable[[str], T] = str):
    """Read and optionally cast an environment variable."""
    value = os.environ.get(name)
    if value is None:
        return default
    try:
        return cast(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid value for environment variable {name}") from exc

def is_truthy(value: str | None) -> bool:
    """Interpret common affirmative environment values."""
    return (value or "").strip().lower() in {"1", "true", "yes", "on", "enabled"}
