"""Anagram detection using normalized character frequencies."""
from collections import Counter
import unicodedata

def signature(value: str) -> Counter[str]:
    """Build a case-insensitive signature ignoring whitespace."""
    normalized=unicodedata.normalize("NFKC",value).casefold()
    return Counter(c for c in normalized if not c.isspace())

def are_anagrams(left: str, right: str) -> bool:
    """Return whether two strings contain the same normalized characters."""
    return signature(left)==signature(right)
