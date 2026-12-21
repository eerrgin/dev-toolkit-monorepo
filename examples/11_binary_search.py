"""Search a sorted list with binary search."""
from algorithms.searching import binary_search

if __name__ == "__main__":
    values = [3, 8, 12, 20, 31]
    target = 20
    print(f"{target} is at index {binary_search(values, target)}")
