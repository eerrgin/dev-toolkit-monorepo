"""Use a stack to reverse a sequence."""
from structures.stack import Stack

def reverse_items(items: list[str]) -> list[str]:
    stack: Stack[str] = Stack()
    for item in items:
        stack.push(item)
    reversed_items = []
    while not stack.is_empty():
        reversed_items.append(stack.pop())
    return reversed_items

if __name__ == "__main__":
    print(reverse_items(["learn", "build", "share"]))
