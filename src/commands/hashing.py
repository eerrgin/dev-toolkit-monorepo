"""Cryptographic digest helpers for integrity checks, not passwords."""
import hashlib

def digest_text(value: str, algorithm: str = "sha256") -> str:
    """Return a hexadecimal digest of UTF-8 text."""
    try:
        digest = hashlib.new(algorithm)
    except ValueError as exc:
        raise ValueError(f"unsupported hash algorithm: {algorithm}") from exc
    digest.update(value.encode("utf-8"))
    return digest.hexdigest()

def verify_text(value: str, expected: str, algorithm: str = "sha256") -> bool:
    """Compare a text digest with an expected hexadecimal digest."""
    return digest_text(value, algorithm).lower() == expected.strip().lower()
