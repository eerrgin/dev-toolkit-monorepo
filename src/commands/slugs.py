"""URL-friendly slug generation with Unicode normalization."""
import re
import unicodedata

def slugify(value: str, separator: str = "-") -> str:
    """Convert text to a lowercase ASCII slug."""
    if not separator or any(ch.isalnum() for ch in separator):
        raise ValueError("separator must be non-empty and contain no letters or digits")
    text = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", separator, text.lower())
    return text.strip(separator)
