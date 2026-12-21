"""Binary search tree with insertion and in-order traversal."""
from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar
T=TypeVar("T")
@dataclass
class _Node(Generic[T]):
    value:T; left:"_Node[T]|None"=None; right:"_Node[T]|None"=None
class BinarySearchTree(Generic[T]):
    """Unbalanced BST; sorted insertions can make operations O(n)."""
    def __init__(self): self.root:_Node[T]|None=None
    def insert(self,value:T)->None:
        if self.root is None: self.root=_Node(value); return
        node=self.root
        while True:
            if value<node.value:
                if node.left is None: node.left=_Node(value); return
                node=node.left
            else:
                if node.right is None: node.right=_Node(value); return
                node=node.right
    def inorder(self)->Iterator[T]:
        def walk(node):
            if node is not None: yield from walk(node.left); yield node.value; yield from walk(node.right)
        return walk(self.root)
