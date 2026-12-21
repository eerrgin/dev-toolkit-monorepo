"""Process tasks in ascending priority order."""
from structures.min_heap import MinHeap

if __name__ == "__main__":
    tasks = MinHeap([(3, "write notes"), (1, "review lesson"), (2, "run tests")])
    while len(tasks):
        print(tasks.pop())
