"""Path manipulation helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Iterator


def expand(path: str | Path) -> Path:
    """Expand user home and resolve to absolute path."""
    return Path(path).expanduser().resolve()


def is_within(child: str | Path, parent: str | Path) -> bool:
    """Return True if child is located under parent."""
    try:
        Path(child).resolve().relative_to(Path(parent).resolve())
        return True
    except ValueError:
        return False


def list_files(
    directory: str | Path,
    *,
    pattern: str = "*",
    recursive: bool = False,
) -> list[Path]:
    """List files matching pattern under directory."""
    root = Path(directory)
    if not root.is_dir():
        return []
    if recursive:
        return sorted(p for p in root.rglob(pattern) if p.is_file())
    return sorted(p for p in root.glob(pattern) if p.is_file())


def iter_files(
    directory: str | Path,
    *,
    pattern: str = "*",
    recursive: bool = False,
) -> Iterator[Path]:
    """Iterate files matching pattern under directory."""
    root = Path(directory)
    if not root.is_dir():
        return
    iterator = root.rglob(pattern) if recursive else root.glob(pattern)
    for p in iterator:
        if p.is_file():
            yield p


def relative_to(path: str | Path, base: str | Path) -> Path:
    """Return path relative to base, or the original path if not possible."""
    try:
        return Path(path).resolve().relative_to(Path(base).resolve())
    except ValueError:
        return Path(path)
