"""Duplicate detection and extraction helpers."""
from collections.abc import Iterable
from typing import TypeVar
T=TypeVar("T")

def has_duplicates(items: Iterable[T]) -> bool:
    """Return early when a repeated hashable value is found."""
    seen:set[T]=set()
    for item in items:
        if item in seen: return True
        seen.add(item)
    return False

def duplicates(items: Iterable[T]) -> list[T]:
    """Return each duplicated value once, in order of second appearance."""
    seen:set[T]=set(); found:set[T]=set(); result=[]
    for item in items:
        if item in seen and item not in found: result.append(item); found.add(item)
        seen.add(item)
    return result
