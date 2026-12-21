# A Practical Testing Strategy

Test behavior at three levels:

- **Examples:** a normal input demonstrates the expected result.
- **Boundaries:** empty collections, one item, zero, and maximum/minimum values.
- **Invalid inputs:** wrong types, malformed text, and out-of-range values.

Prefer deterministic tests. Avoid depending on current time, network access, or random outcomes unless the test controls those dependencies. A passing test suite is evidence about tested behavior, not proof that software has no bugs.
