# Dev Toolkit Monorepo

An original, dependency-free Python learning project containing practical developer helpers, classic algorithms, data structures, examples, and tests. The repository is designed for students who want to read small implementations, run them, and learn by changing them.

## Requirements

- Python 3.10 or newer
- No runtime third-party dependencies

## Install

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -e .
```

## Project map

- `src/core/` — configuration, validation, logging, file, path, text, and time helpers.
- `src/commands/` — small reusable utilities for text, JSON, CSV, URLs, hashing, files, and more.
- `src/algorithms/` — searching, sorting, recursion, number theory, strings, and graph traversal.
- `src/structures/` — stacks, queues, linked lists, hash tables, trees, heaps, graphs, and tries.
- `examples/` — runnable beginner-friendly demonstrations.
- `tests/` — standard-library unit tests.
- `docs/` — a progressive learning path and topic guides.

## Try an example

```bash
python examples/04_fizzbuzz.py
python examples/08_two_sum.py
python examples/16_graph_bfs.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

Or install the optional development dependencies and run `pytest`.

## Learning resources

- [Türkçe öğrenme rehberi](docs/TR-README.md)
- [Staged learning roadmap](docs/26-learning-roadmap.md)
- [Practice projects](docs/27-practice-projects.md)
- [Coding exercises](exercises/README.md)
- [Git basics](docs/28-git-basics.md)
- [Testing strategy](docs/29-testing-strategy.md)
- [Contributing](CONTRIBUTING.md)

## Learning approach

Start with the examples, read the matching implementation, then write a test for a small change. Compare the simple educational implementation with Python's built-in tools and note the differences in complexity and edge-case handling.

## License

MIT. See [LICENSE](LICENSE). All source code and lessons in this repository are newly written for this project; no third-party code snippets or copied tutorial text are intentionally included.
