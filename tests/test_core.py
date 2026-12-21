import json
import logging
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from core import (
    Config,
    ValidationError,
    dedent_block,
    ensure_dir,
    expand,
    format_bytes,
    format_iso,
    format_kv,
    format_list,
    format_table,
    from_timestamp,
    get_bool,
    get_env,
    get_float,
    get_int,
    get_logger,
    human_delta,
    indent,
    is_email,
    is_uuid,
    is_within,
    iter_files,
    iter_lines,
    join_nonempty,
    list_files,
    normalize_whitespace,
    parse_iso,
    read_json,
    read_text,
    relative_to,
    require_email,
    require_in_range,
    require_non_empty,
    require_one_of,
    require_type,
    require_env,
    set_env,
    set_level,
    slugify,
    to_timestamp,
    truncate,
    unset_env,
    utc_now,
    write_json,
    write_text,
)


class CoreTests(unittest.TestCase):
    def test_config_operations(self):
        config = Config({"mode": "test"})
        config.set("ready", True)
        config.update({"count": 2})
        self.assertEqual(config.get("mode"), "test")
        self.assertEqual(config["count"], 2)
        self.assertIn("ready", config)
        self.assertEqual(config.to_dict()["ready"], True)

    def test_config_loaders(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "settings.json"
            path.write_text('{"port": 8080}', encoding="utf-8")
            config = Config()
            config.load_json(path)
            self.assertEqual(config.get("port"), 8080)
        with patch.dict(os.environ, {"TOOLKIT_REGION": "eu"}):
            config.load_env()
        self.assertEqual(config.get("region"), "eu")

    def test_validators(self):
        self.assertEqual(require_non_empty(" value "), " value ")
        self.assertEqual(require_type(3, int), 3)
        self.assertEqual(require_in_range(4, 1, 5), 4)
        self.assertEqual(require_one_of("a", ["a", "b"]), "a")
        self.assertTrue(is_email("person@example.com"))
        self.assertTrue(is_uuid("123e4567-e89b-12d3-a456-426614174000"))
        self.assertEqual(require_email("person@example.com"), "person@example.com")
        with self.assertRaises(ValidationError):
            require_non_empty("  ")

    def test_io_helpers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nested" / "data.txt"
            write_text(path, "hello")
            self.assertEqual(read_text(path), "hello")
            self.assertEqual(list(iter_lines(path)), ["hello"])
            payload = {"ok": True, "items": [1, 2]}
            json_path = path.with_suffix(".json")
            write_json(json_path, payload)
            self.assertEqual(read_json(json_path), payload)
            self.assertTrue(ensure_dir(path.parent).is_dir())

    def test_path_helpers(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            child = root / "child"
            child.mkdir()
            (child / "a.txt").write_text("a", encoding="utf-8")
            self.assertEqual(expand(child), child.resolve())
            self.assertTrue(is_within(child, root))
            self.assertEqual(len(list_files(root, pattern="*.txt", recursive=True)), 1)
            self.assertEqual(len(list(iter_files(root, recursive=True))), 1)
            self.assertEqual(relative_to(child, root), Path("child"))

    def test_time_helpers(self):
        moment = datetime(2024, 1, 1, tzinfo=timezone.utc)
        self.assertEqual(from_timestamp(to_timestamp(moment)), moment)
        self.assertEqual(parse_iso(format_iso(moment)), moment)
        self.assertEqual(human_delta(3661), "1h 1m 1s")
        self.assertTrue(utc_now().tzinfo is not None)

    def test_environment_helpers(self):
        values = {
            "CORE_TEXT": "value",
            "CORE_BOOL": "yes",
            "CORE_INT": "12",
            "CORE_FLOAT": "1.5",
        }
        with patch.dict(os.environ, values):
            self.assertEqual(get_env("CORE_TEXT"), "value")
            self.assertTrue(get_bool("CORE_BOOL"))
            self.assertEqual(get_int("CORE_INT"), 12)
            self.assertEqual(get_float("CORE_FLOAT"), 1.5)
            self.assertEqual(require_env("CORE_TEXT"), "value")
        with patch.dict(os.environ, {}, clear=True):
            set_env("CORE_TEMP", "x")
            self.assertEqual(get_env("CORE_TEMP"), "x")
            unset_env("CORE_TEMP")
            self.assertIsNone(get_env("CORE_TEMP"))

    def test_text_helpers(self):
        self.assertEqual(slugify("Release Notes"), "release-notes")
        self.assertEqual(truncate("abcdef", 4), "a...")
        self.assertEqual(normalize_whitespace(" a  b\n c "), "a b c")
        self.assertEqual(indent("a\nb"), "    a\n    b")
        self.assertEqual(dedent_block("  a\n  b"), "a\nb")
        self.assertEqual(join_nonempty(["a", "", "b"]), "a b")

    def test_formatters(self):
        self.assertEqual(format_bytes(1024), "1.0 KB")
        self.assertIn("name", format_table([["value"]], headers=["name"]))
        self.assertEqual(format_kv({"a": 1}), "a: 1")
        self.assertEqual(format_list(["a", "b"]), "- a\n- b")

    def test_logger(self):
        logger = get_logger("core-tests", level=logging.WARNING)
        set_level(logger, "DEBUG")
        self.assertEqual(logger.level, logging.DEBUG)


if __name__ == "__main__":
    unittest.main()
