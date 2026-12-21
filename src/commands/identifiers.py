"""Identifier generation using Python's built-in UUID support."""
import uuid

def new_id() -> str:
    """Generate a random UUID4 string."""
    return str(uuid.uuid4())

def stable_id(namespace: str, name: str) -> str:
    """Generate a repeatable UUID5 from a namespace label and name."""
    namespaces = {"dns": uuid.NAMESPACE_DNS, "url": uuid.NAMESPACE_URL, "oid": uuid.NAMESPACE_OID, "x500": uuid.NAMESPACE_X500}
    if namespace not in namespaces:
        raise ValueError(f"unknown namespace: {namespace}")
    return str(uuid.uuid5(namespaces[namespace], name))
