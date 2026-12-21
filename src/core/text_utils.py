"""Text processing helpers."""

from __future__ import annotations

import re
from typing import Iterable


def slugify(text: str, separator: str = "-") -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", separator, text)
    return text.strip(separator)


def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    """Truncate text to max_len, appending suffix if needed."""
    if len(text) <= max_len:
        return text
    if max_len <= len(suffix):
        return text[:max_len]
    return text[: max_len - len(suffix)] + suffix


def normalize_whitespace(text: str) -> str:
    """Collapse consecutive whitespace into a single space."""
    return re.sub(r"\s+", " ", text).strip()


def indent(text: str, prefix: str = "    ") -> str:
    """Indent every line of text with the given prefix."""
    return "\n".join(prefix + line if line else line for line in text.splitlines())


def dedent_block(text: str) -> str:
    """Remove common leading whitespace from all lines."""
    lines = text.splitlines()
    if not lines:
        return text
    non_empty = [ln for ln in lines if ln.strip()]
    if not non_empty:
        return "\n".join(lines)
    min_indent = min(len(ln) - len(ln.lstrip()) for ln in non_empty)
    return "\n".join(ln[min_indent:] if ln.strip() else ln for ln in lines)


def join_nonempty(parts: Iterable[str], sep: str = " ") -> str:
    """Join non-empty strings with separator."""
    return sep.join(p for p in parts if p)
