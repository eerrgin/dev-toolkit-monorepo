"""Custom exception hierarchy for the toolkit."""


class ToolkitError(Exception):
    """Base exception for all toolkit errors."""

    def __init__(self, message: str = "", *, code: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.code = code


class ValidationError(ToolkitError):
    """Raised when input validation fails."""


class ConfigError(ToolkitError):
    """Raised when configuration is invalid or missing."""


class IOError_(ToolkitError):
    """Raised on file or stream I/O failures."""


class CommandError(ToolkitError):
    """Raised when a CLI command cannot complete."""
