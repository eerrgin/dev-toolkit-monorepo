"""Small UTF-8 file helpers for command-line applications."""
from pathlib import Path

def read_text(path: str | Path, encoding: str = "utf-8") -> str:
    """Read a text file using an explicit encoding."""
    return Path(path).read_text(encoding=encoding)

def write_text(path: str | Path, content: str, encoding: str = "utf-8") -> int:
    """Write text, create parent folders, and return written character count."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding=encoding)
    return len(content)
