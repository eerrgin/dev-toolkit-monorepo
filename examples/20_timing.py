"""Measure a small operation with a context manager."""
from commands.timing import measure

if __name__ == "__main__":
    with measure() as result:
        sum(range(100_000))
    print(f"Elapsed: {result['seconds']:.6f} seconds")
