"""Singly linked list with append and iteration."""
from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar
T=TypeVar("T")
@dataclass
class _Node(Generic[T]):
    value:T
    next:"_Node[T] | None"=None
class LinkedList(Generic[T]):
    """Minimal singly linked list for pointer-learning exercises."""
    def __init__(self): self.head:_Node[T]|None=None; self._size=0
    def append(self,value:T)->None:
        node=_Node(value)
        if self.head is None: self.head=node
        else:
            current=self.head
            while current.next is not None: current=current.next
            current.next=node
        self._size+=1
    def __iter__(self)->Iterator[T]:
        current=self.head
        while current is not None: yield current.value; current=current.next
    def __len__(self)->int: return self._size
