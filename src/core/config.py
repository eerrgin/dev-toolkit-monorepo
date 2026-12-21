"""Simple configuration holder with environment override support."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


class Config:
    """Key-value configuration store."""

    def __init__(self, defaults: dict[str, Any] | None = None) -> None:
        self._data: dict[str, Any] = dict(defaults or {})

    def get(self, key: str, default: Any = None) -> Any:
        """Return value for key, falling back to default."""
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self._data[key] = value

    def update(self, mapping: dict[str, Any]) -> None:
        """Merge mapping into current data."""
        self._data.update(mapping)

    def load_json(self, path: str | Path) -> None:
        """Load configuration from a JSON file."""
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            raise ValueError("JSON root must be an object")
        self._data.update(data)

    def load_env(self, prefix: str = "TOOLKIT_") -> None:
        """Override values from environment variables with given prefix."""
        for key, value in os.environ.items():
            if key.startswith(prefix):
                short = key[len(prefix):].lower()
                self._data[short] = value

    def to_dict(self) -> dict[str, Any]:
        """Return a shallow copy of the configuration."""
        return dict(self._data)

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def __getitem__(self, key: str) -> Any:
        return self._data[key]
