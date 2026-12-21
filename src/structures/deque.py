"""A double-ended queue wrapper."""
from collections import deque
from typing import Deque, Generic, TypeVar
T=TypeVar("T")
class DequeBuffer(Generic[T]):
    """Allow efficient insertion and removal at both ends."""
    def __init__(self): self._items:Deque[T]=deque()
    def append_left(self,item:T)->None: self._items.appendleft(item)
    def append_right(self,item:T)->None: self._items.append(item)
    def pop_left(self)->T: return self._items.popleft()
    def pop_right(self)->T: return self._items.pop()
    def __len__(self)->int: return len(self._items)
