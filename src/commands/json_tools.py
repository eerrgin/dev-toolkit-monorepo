"""Safe JSON loading, pretty printing, and dotted lookup."""
import json
from typing import Any

def loads(text: str) -> Any:
    """Parse JSON and preserve the standard library's useful errors."""
    return json.loads(text)

def pretty(value: Any, *, sort_keys: bool = True) -> str:
    """Serialize JSON with stable indentation for readable diffs."""
    return json.dumps(value, indent=2, ensure_ascii=False, sort_keys=sort_keys)

def get_path(value: Any, path: str, default: Any = None) -> Any:
    """Read a dotted dictionary path; return default when absent."""
    current = value
    for part in path.split(".") if path else []:
        if not isinstance(current, dict) or part not in current:
            return default
        current = current[part]
    return current
