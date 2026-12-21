"""URL parsing and query-string helpers."""
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit

def split_url(value: str):
    """Return urllib's structured URL components."""
    return urlsplit(value)

def query_dict(value: str) -> dict[str, list[str]]:
    """Parse a query string into lists, preserving repeated keys."""
    return parse_qs(value, keep_blank_values=True)

def add_query(url: str, **params: str) -> str:
    """Append or replace query parameters while preserving URL parts."""
    parts = urlsplit(url)
    current = parse_qs(parts.query, keep_blank_values=True)
    current.update({key: [value] for key, value in params.items()})
    query = urlencode([(k, v) for k, values in current.items() for v in values])
    return urlunsplit((parts.scheme, parts.netloc, parts.path, query, parts.fragment))
