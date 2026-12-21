"""Path inspection helpers that avoid changing the filesystem."""
from pathlib import Path

def suffix_chain(path: str | Path) -> tuple[str, ...]:
    """Return suffixes such as ('.tar', '.gz') for archive.tar.gz."""
    return tuple(Path(path).suffixes)

def is_within(child: str | Path, parent: str | Path) -> bool:
    """Check lexical path containment after resolving both paths."""
    try:
        Path(child).resolve().relative_to(Path(parent).resolve())
        return True
    except ValueError:
        return False
