"""Explore a tiny social graph with breadth-first search."""
from algorithms.graph import breadth_first_search

if __name__ == "__main__":
    friends = {"Ada": ["Grace", "Linus"], "Grace": ["Edsger"], "Linus": [], "Edsger": []}
    print(breadth_first_search(friends, "Ada"))
