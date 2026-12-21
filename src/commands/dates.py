"""Date and time parsing helpers with explicit ISO formats."""
from datetime import date, datetime, timezone

def parse_date(value: str) -> date:
    """Parse an ISO-8601 calendar date."""
    return date.fromisoformat(value)

def parse_datetime(value: str) -> datetime:
    """Parse an ISO-8601 datetime; timezone-naive values stay naive."""
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def utc_now() -> datetime:
    """Return the current timezone-aware UTC datetime."""
    return datetime.now(timezone.utc)
