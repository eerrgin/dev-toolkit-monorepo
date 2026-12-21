# Testing Small Programs

Tests describe behavior with examples. A good test name explains the situation and expected result.

```python
import unittest
from algorithms.searching import binary_search

class BinarySearchTests(unittest.TestCase):
    def test_returns_index_when_value_exists(self):
        self.assertEqual(binary_search([2, 4, 6], 4), 1)
```

Run the suite with `python -m unittest discover -s tests -v`. Include normal, boundary, and invalid-input cases.
