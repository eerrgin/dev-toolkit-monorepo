"""CSV helpers that use only Python's standard library."""
import csv
import io
from collections.abc import Iterable, Mapping

def read_rows(text: str) -> list[dict[str, str]]:
    """Read a CSV string into dictionaries using its header row."""
    return list(csv.DictReader(io.StringIO(text, newline="")))

def write_rows(rows: Iterable[Mapping[str, object]], fieldnames: list[str]) -> str:
    """Write mappings to CSV with deterministic column order."""
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()
