"""Build and iterate through a linked list."""
from structures.linked_list import LinkedList

if __name__ == "__main__":
    lesson_order = LinkedList[str]()
    for topic in ["variables", "loops", "functions"]:
        lesson_order.append(topic)
    print(list(lesson_order))
