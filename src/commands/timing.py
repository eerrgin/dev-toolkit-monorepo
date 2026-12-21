"""Small timing context manager for profiling experiments."""
from contextlib import contextmanager
from time import perf_counter
from collections.abc import Iterator

@contextmanager
def measure() -> Iterator[dict[str, float]]:
    """Yield a result dictionary populated with elapsed seconds on exit."""
    result: dict[str, float] = {}
    start = perf_counter()
    try:
        yield result
    finally:
        result["seconds"] = perf_counter() - start
