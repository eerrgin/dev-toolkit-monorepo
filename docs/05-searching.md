# Searching Sequences

Linear search checks items one by one and works on any sequence. Binary search is faster on large sorted sequences because each comparison discards half of the remaining range.

```python
from algorithms.searching import binary_search
print(binary_search([3, 8, 12, 20], 12))  # 2
```

Binary search requires ascending input. Sorting the data first has a cost, so consider how often the sequence will be searched.
