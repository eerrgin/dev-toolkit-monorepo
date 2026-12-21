"""Simulate a tiny service desk queue."""
from structures.queue import Queue

if __name__ == "__main__":
    waiting = Queue[str]()
    for name in ["Ada", "Grace", "Linus"]:
        waiting.enqueue(name)
    while not waiting.is_empty():
        print("Now serving:", waiting.dequeue())
