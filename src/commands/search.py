"""Simple in-memory search and filtering."""
from collections.abc import Iterable

def contains_all(text: str, terms: Iterable[str], *, case_sensitive: bool = False) -> bool:
    """Return true when every term occurs in text."""
    if not case_sensitive:
        text, terms = text.casefold(), (term.casefold() for term in terms)
    return all(term in text for term in terms)

def find_indices(items: Iterable[str], term: str) -> list[int]:
    """Return positions of items containing a case-insensitive term."""
    needle = term.casefold()
    return [index for index, item in enumerate(items) if needle in item.casefold()]
