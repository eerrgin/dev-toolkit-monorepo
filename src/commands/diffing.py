"""Readable line differences using Python's difflib."""
import difflib

def unified_diff(before: str, after: str, from_name: str = "before", to_name: str = "after") -> str:
    """Return a unified diff; equal inputs produce an empty string."""
    lines = difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile=from_name, tofile=to_name)
    return "".join(lines)

def similarity(before: str, after: str) -> float:
    """Return a 0..1 sequence similarity ratio."""
    return difflib.SequenceMatcher(a=before, b=after).ratio()
