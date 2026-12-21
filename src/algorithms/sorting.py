"""Elementary sorting algorithms for learning and comparison."""
from collections.abc import MutableSequence
from typing import TypeVar
T=TypeVar("T")

def bubble_sort(values: MutableSequence[T]) -> MutableSequence[T]:
    """Sort in place with adjacent swaps; useful for teaching O(n²)."""
    n=len(values)
    for end in range(n-1,0,-1):
        changed=False
        for i in range(end):
            if values[i] > values[i+1]: values[i],values[i+1]=values[i+1],values[i]; changed=True
        if not changed: break
    return values

def insertion_sort(values: MutableSequence[T]) -> MutableSequence[T]:
    """Stable in-place insertion sort."""
    for i in range(1,len(values)):
        item=values[i]; j=i-1
        while j>=0 and values[j]>item: values[j+1]=values[j]; j-=1
        values[j+1]=item
    return values

def selection_sort(values: MutableSequence[T]) -> MutableSequence[T]:
    """In-place selection sort with O(n²) comparisons."""
    for i in range(len(values)):
        smallest=min(range(i,len(values)),key=values.__getitem__)
        values[i],values[smallest]=values[smallest],values[i]
    return values
