"""A first-in, first-out queue."""
from collections import deque
from typing import Deque, Generic, TypeVar
T=TypeVar("T")
class Queue(Generic[T]):
    """Queue with O(1) append and removal from the front."""
    def __init__(self): self._items:Deque[T]=deque()
    def enqueue(self,item:T)->None: self._items.append(item)
    def dequeue(self)->T:
        if not self._items: raise IndexError("dequeue from empty queue")
        return self._items.popleft()
    def is_empty(self)->bool: return not self._items
    def __len__(self)->int: return len(self._items)
