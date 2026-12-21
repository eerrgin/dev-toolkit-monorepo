# Functions and Small Responsibilities

A function should have a clear name, a focused job, and explicit inputs and outputs. Prefer returning a value over printing from reusable library code.

```python
def area(width: float, height: float) -> float:
    if width < 0 or height < 0:
        raise ValueError("dimensions cannot be negative")
    return width * height
```

The validation makes the contract visible. The return value lets a caller print, store, test, or combine the result.
