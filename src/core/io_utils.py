"""File and stream I/O helpers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator

from .errors import IOError_


def read_text(path: str | Path, encoding: str = "utf-8") -> str:
    """Read entire file as text."""
    try:
        return Path(path).read_text(encoding=encoding)
    except OSError as exc:
        raise IOError_(f"cannot read {path}: {exc}") from exc


def write_text(path: str | Path, content: str, encoding: str = "utf-8") -> None:
    """Write text to file, creating parent directories if needed."""
    p = Path(path)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding=encoding)
    except OSError as exc:
        raise IOError_(f"cannot write {path}: {exc}") from exc


def read_json(path: str | Path) -> Any:
    """Read and parse a JSON file."""
    text = read_text(path)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise IOError_(f"invalid JSON in {path}: {exc}") from exc


def write_json(
    path: str | Path,
    data: Any,
    *,
    indent: int = 2,
    ensure_ascii: bool = False,
) -> None:
    """Serialize data to a JSON file."""
    content = json.dumps(data, indent=indent, ensure_ascii=ensure_ascii)
    write_text(path, content + "\n")


def iter_lines(path: str | Path, encoding: str = "utf-8") -> Iterator[str]:
    """Yield lines from a text file without loading all into memory."""
    try:
        with open(path, encoding=encoding) as fh:
            for line in fh:
                yield line.rstrip("\n")
    except OSError as exc:
        raise IOError_(f"cannot read {path}: {exc}") from exc


def ensure_dir(path: str | Path) -> Path:
    """Create directory (and parents) if it does not exist."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p
