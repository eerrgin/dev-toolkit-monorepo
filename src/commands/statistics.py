"""Small descriptive statistics for numeric iterables."""
from collections.abc import Iterable
from statistics import mean, median, multimode, pstdev

def summarize(values: Iterable[float]) -> dict[str, float | list[float]]:
    """Return count, mean, median, modes, and population deviation."""
    data = list(values)
    if not data:
        raise ValueError("at least one value is required")
    return {"count": float(len(data)), "mean": mean(data), "median": median(data), "modes": multimode(data), "population_stdev": pstdev(data)}
