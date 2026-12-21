"""Collection operations with predictable ordering."""
from collections.abc import Iterable, TypeVar
T = TypeVar("T")

def unique(items: Iterable[T]) -> list[T]:
    """Return first occurrences in input order; items must be hashable."""
    return list(dict.fromkeys(items))

def chunked(items: Iterable[T], size: int) -> list[list[T]]:
    """Split an iterable into lists no larger than size."""
    if size <= 0:
        raise ValueError("size must be positive")
    result: list[list[T]] = []
    chunk: list[T] = []
    for item in items:
        chunk.append(item)
        if len(chunk) == size:
            result.append(chunk)
            chunk = []
    if chunk:
        result.append(chunk)
    return result
