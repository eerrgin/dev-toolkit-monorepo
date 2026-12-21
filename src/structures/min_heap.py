"""A min-heap wrapper with a small explicit API."""
import heapq
from typing import Generic, TypeVar
T=TypeVar("T")
class MinHeap(Generic[T]):
    """Return the smallest inserted item first."""
    def __init__(self,items=()): self._items=list(items); heapq.heapify(self._items)
    def push(self,item:T)->None: heapq.heappush(self._items,item)
    def pop(self)->T:
        if not self._items: raise IndexError("pop from empty heap")
        return heapq.heappop(self._items)
    def peek(self)->T:
        if not self._items: raise IndexError("peek from empty heap")
        return self._items[0]
    def __len__(self)->int: return len(self._items)
