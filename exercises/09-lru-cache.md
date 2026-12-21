# Exercise 9 — LRU Cache

**Level:** Stretch

Implement a least-recently-used cache with a fixed positive capacity.

Requirements:
- Support `get` and `put` operations.
- A successful `get` marks an item as recently used.
- Inserting beyond capacity evicts the least recently used item.
- Target O(1) average operation time using a dictionary and doubly linked list, or compare with an ordered mapping.
- Test capacity one and repeated updates.
