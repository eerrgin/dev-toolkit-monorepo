"""Tiny safe-by-default string template substitution."""
from string import Template

def render(template: str, values: dict[str, object], *, strict: bool = True) -> str:
    """Substitute named placeholders; strict mode rejects missing keys."""
    engine = Template(template)
    if strict:
        return engine.substitute({key: str(value) for key, value in values.items()})
    return engine.safe_substitute({key: str(value) for key, value in values.items()})
