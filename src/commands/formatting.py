"""Formatting helpers for terminal-friendly output."""
from collections.abc import Iterable

def table(rows: Iterable[Iterable[object]], headers: Iterable[str]) -> str:
    """Render a plain-text table with aligned columns."""
    data = [list(map(str, row)) for row in rows]
    head = list(map(str, headers))
    width = max(len(head), max((len(row) for row in data), default=0))
    data = [row + [""] * (width-len(row)) for row in data]
    head += [""] * (width-len(head))
    widths = [max(len(head[i]), *(len(row[i]) for row in data)) for i in range(width)] if width else []
    render = lambda row: " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row))
    return "\n".join([render(head), "-+-".join("-"*w for w in widths), *(render(row) for row in data)])
