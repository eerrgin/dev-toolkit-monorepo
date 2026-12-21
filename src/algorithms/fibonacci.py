"""Fibonacci implementations illustrating time/space trade-offs."""
from functools import lru_cache

def fibonacci_iterative(n: int) -> int:
    """Compute the zero-based Fibonacci number in O(n) time and O(1) space."""
    if n<0: raise ValueError("n must be non-negative")
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a

@lru_cache(maxsize=None)
def fibonacci_memoized(n: int) -> int:
    """Compute Fibonacci recursively with memoization."""
    if n<0: raise ValueError("n must be non-negative")
    if n<2: return n
    return fibonacci_memoized(n-1)+fibonacci_memoized(n-2)
