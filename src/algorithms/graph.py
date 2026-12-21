"""Graph traversal for adjacency-list graphs."""
from collections import deque
from collections.abc import Hashable, Mapping, Iterable
T=Hashable

def breadth_first_search(graph: Mapping[T,Iterable[T]], start: T) -> list[T]:
    """Visit reachable vertices in breadth-first order."""
    visited={start}; queue=deque([start]); order=[]
    while queue:
        node=queue.popleft(); order.append(node)
        for neighbor in graph.get(node,()):
            if neighbor not in visited: visited.add(neighbor); queue.append(neighbor)
    return order

def depth_first_search(graph: Mapping[T,Iterable[T]], start: T) -> list[T]:
    """Visit reachable vertices in iterative depth-first order."""
    visited=set(); stack=[start]; order=[]
    while stack:
        node=stack.pop()
        if node in visited: continue
        visited.add(node); order.append(node)
        stack.extend(reversed(list(graph.get(node,()))))
    return order
