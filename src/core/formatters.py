"""Output formatting helpers."""

from __future__ import annotations

from typing import Any, Mapping, Sequence


def format_bytes(num: int | float, precision: int = 1) -> str:
    """Format byte count into human-readable string."""
    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    value = float(num)
    for unit in units:
        if abs(value) < 1024.0:
            return f"{value:.{precision}f} {unit}"
        value /= 1024.0
    return f"{value:.{precision}f} EB"


def format_table(
    rows: Sequence[Sequence[Any]],
    headers: Sequence[str] | None = None,
    *,
    sep: str = " | ",
) -> str:
    """Format rows as a simple aligned text table."""
    if not rows and not headers:
        return ""
    data = [list(map(str, row)) for row in rows]
    if headers:
        data = [list(headers)] + data
    if not data:
        return ""
    widths = [max(len(row[i]) for row in data) for i in range(len(data[0]))]
    lines: list[str] = []
    for idx, row in enumerate(data):
        line = sep.join(cell.ljust(widths[i]) for i, cell in enumerate(row))
        lines.append(line)
        if idx == 0 and headers:
            lines.append(sep.join("-" * w for w in widths))
    return "\n".join(lines)


def format_kv(mapping: Mapping[str, Any], *, sep: str = ": ") -> str:
    """Format a mapping as key-value lines."""
    if not mapping:
        return ""
    max_key = max(len(str(k)) for k in mapping)
    return "\n".join(f"{str(k).ljust(max_key)}{sep}{v}" for k, v in mapping.items())


def format_list(items: Sequence[Any], *, bullet: str = "- ") -> str:
    """Format a sequence as a bullet list."""
    return "\n".join(f"{bullet}{item}" for item in items)
