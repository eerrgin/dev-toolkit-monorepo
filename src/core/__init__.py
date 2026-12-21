"""Core utilities package."""

from .config import Config
from .env_utils import get_bool, get_env, get_float, get_int, require_env, set_env, unset_env
from .errors import CommandError, ConfigError, IOError_, ToolkitError, ValidationError
from .formatters import format_bytes, format_kv, format_list, format_table
from .io_utils import ensure_dir, iter_lines, read_json, read_text, write_json, write_text
from .logger import get_logger, set_level
from .path_utils import expand, is_within, iter_files, list_files, relative_to
from .text_utils import dedent_block, indent, join_nonempty, normalize_whitespace, slugify, truncate
from .time_utils import format_iso, from_timestamp, human_delta, parse_iso, to_timestamp, utc_now
from .validators import (
    is_email,
    is_uuid,
    require_email,
    require_in_range,
    require_non_empty,
    require_one_of,
    require_type,
)

__all__ = [
    "Config", "CommandError", "ConfigError", "IOError_", "ToolkitError",
    "ValidationError", "get_bool", "get_env", "get_float", "get_int",
    "require_env", "set_env", "unset_env", "format_bytes", "format_kv",
    "format_list", "format_table", "ensure_dir", "iter_lines", "read_json",
    "read_text", "write_json", "write_text", "get_logger", "set_level",
    "expand", "is_within", "iter_files", "list_files", "relative_to",
    "dedent_block", "indent", "join_nonempty", "normalize_whitespace",
    "slugify", "truncate", "format_iso", "from_timestamp", "human_delta",
    "parse_iso", "to_timestamp", "utc_now", "is_email", "is_uuid",
    "require_email", "require_in_range", "require_non_empty",
    "require_one_of", "require_type",
]
