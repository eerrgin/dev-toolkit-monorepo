"""Time and date helpers."""

from __future__ import annotations

from datetime import datetime, timezone, timedelta
from typing import Optional


def utc_now() -> datetime:
    """Return current UTC datetime with timezone info."""
    return datetime.now(timezone.utc)


def to_timestamp(dt: datetime) -> float:
    """Convert datetime to Unix timestamp."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.timestamp()


def from_timestamp(ts: float) -> datetime:
    """Convert Unix timestamp to UTC datetime."""
    return datetime.fromtimestamp(ts, tz=timezone.utc)


def format_iso(dt: Optional[datetime] = None) -> str:
    """Format datetime as ISO 8601 string. Defaults to now."""
    if dt is None:
        dt = utc_now()
    return dt.isoformat()


def parse_iso(value: str) -> datetime:
    """Parse an ISO 8601 string into a datetime."""
    return datetime.fromisoformat(value)


def human_delta(seconds: float) -> str:
    """Return a human-readable duration string."""
    if seconds < 0:
        return f"-{human_delta(-seconds)}"
    delta = timedelta(seconds=int(seconds))
    days = delta.days
    hours, rem = divmod(delta.seconds, 3600)
    minutes, secs = divmod(rem, 60)
    parts: list[str] = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs or not parts:
        parts.append(f"{secs}s")
    return " ".join(parts)
