"""Text cleanup and inspection helpers."""
import re
import unicodedata

def normalize_whitespace(value: str) -> str:
    """Collapse all whitespace runs into one ASCII space."""
    return " ".join(value.split())

def reverse_words(value: str) -> str:
    """Reverse word order without changing each word."""
    return " ".join(reversed(value.split()))

def character_counts(value: str) -> dict[str, int]:
    """Count characters, preserving case and punctuation."""
    counts: dict[str, int] = {}
    for char in value:
        counts[char] = counts.get(char, 0) + 1
    return counts

def remove_diacritics(value: str) -> str:
    """Return a plain-letter approximation of Unicode text."""
    normalized = unicodedata.normalize("NFKD", value)
    return "".join(c for c in normalized if not unicodedata.combining(c))

def words(value: str) -> list[str]:
    """Extract Unicode-aware word-like tokens."""
    return re.findall(r"\w+", value, flags=re.UNICODE)
