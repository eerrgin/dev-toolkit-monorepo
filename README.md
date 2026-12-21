# dev-toolkit

A modular collection of developer utilities written in pure Python.

## Requirements

- Python 3.10 or newer

## Installation

```bash
python -m pip install -e .
```

## Usage

The core package provides configuration, validation, logging, file I/O, path,
time, environment, text, and formatting helpers.

```python
from core import Config, format_bytes, slugify

settings = Config({"mode": "development"})
print(settings.get("mode"))
print(format_bytes(2048))
print(slugify("Release Notes"))
```

## Development

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

## License

MIT
