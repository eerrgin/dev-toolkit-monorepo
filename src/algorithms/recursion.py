"""Small recursive examples with explicit input contracts."""
def factorial(n: int) -> int:
    """Return n! for non-negative integers."""
    if n<0: raise ValueError("n must be non-negative")
    return 1 if n<2 else n*factorial(n-1)

def sum_recursive(values: list[int]) -> int:
    """Sum a list recursively; iterative sum is preferable for large lists."""
    if not values: return 0
    return values[0]+sum_recursive(values[1:])
