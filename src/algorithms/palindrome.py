"""Palindrome checks with configurable normalization."""
import unicodedata

def is_palindrome(value: str, *, ignore_non_alnum: bool = True) -> bool:
    """Compare text with its reverse, optionally ignoring punctuation/case."""
    text=value.casefold()
    if ignore_non_alnum: text="".join(c for c in text if c.isalnum())
    return text==text[::-1]

def normalized_palindrome(value: str) -> bool:
    """Ignore combining marks as well as punctuation and letter case."""
    decomposed=unicodedata.normalize("NFKD",value.casefold())
    plain="".join(c for c in decomposed if c.isalnum() and not unicodedata.combining(c))
    return plain==plain[::-1]
