# Files and Paths

Use `pathlib.Path` to work with paths across operating systems. Prefer explicit encodings such as UTF-8 when reading and writing text.

A path is not automatically safe just because it came from a user. If an application accepts a relative path, resolve it and verify that it remains inside the intended base directory before accessing files.
