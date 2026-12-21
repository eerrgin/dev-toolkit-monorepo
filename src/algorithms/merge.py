"""Merge sorted sequences without mutating either input."""
from collections.abc import Sequence
from typing import TypeVar
T=TypeVar("T")

def merge_sorted(left: Sequence[T], right: Sequence[T]) -> list[T]:
    """Merge two ascending sequences in O(n+m) time."""
    i=j=0; result: list[T]=[]
    while i<len(left) and j<len(right):
        if left[i]<=right[j]: result.append(left[i]); i+=1
        else: result.append(right[j]); j+=1
    result.extend(left[i:]); result.extend(right[j:])
    return result
