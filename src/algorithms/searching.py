"""Searching algorithms for sorted and unsorted sequences."""
from collections.abc import Sequence
from typing import TypeVar
T=TypeVar("T")

def linear_search(items: Sequence[T], target: T) -> int:
    """Return first matching index, or -1."""
    for i,item in enumerate(items):
        if item==target: return i
    return -1

def binary_search(items: Sequence[T], target: T) -> int:
    """Find target in an ascending sequence in O(log n) time."""
    low,high=0,len(items)-1
    while low<=high:
        mid=(low+high)//2
        if items[mid]==target: return mid
        if items[mid]<target: low=mid+1
        else: high=mid-1
    return -1
