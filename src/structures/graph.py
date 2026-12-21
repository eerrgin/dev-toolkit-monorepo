"""Undirected graph backed by adjacency sets."""
from collections.abc import Hashable
T=Hashable
class Graph:
    """A simple graph that automatically creates vertices on connect."""
    def __init__(self): self._adj:dict[T,set[T]]={}
    def add_vertex(self,vertex:T)->None: self._adj.setdefault(vertex,set())
    def connect(self,left:T,right:T)->None:
        self.add_vertex(left); self.add_vertex(right)
        self._adj[left].add(right); self._adj[right].add(left)
    def neighbors(self,vertex:T)->frozenset[T]: return frozenset(self._adj.get(vertex,set()))
    def vertices(self)->frozenset[T]: return frozenset(self._adj)
    def __len__(self)->int: return len(self._adj)
