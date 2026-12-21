"""Human-readable byte sizes and safe binary conversions."""
UNITS = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")

def format_bytes(size: int, precision: int = 1) -> str:
    """Format a non-negative byte count using powers of 1024."""
    if size < 0:
        raise ValueError("size must be non-negative")
    value = float(size)
    for unit in UNITS:
        if value < 1024 or unit == UNITS[-1]:
            return f"{value:.{precision}f} {unit}"
        value /= 1024
    raise AssertionError("unreachable")

def parse_hex(value: str) -> bytes:
    """Decode hexadecimal text, allowing surrounding whitespace."""
    return bytes.fromhex(value)
