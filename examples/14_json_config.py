"""Read a small JSON configuration without third-party packages."""
from commands.json_tools import get_path, loads

CONFIG = '{"app": {"name": "Study Tool", "debug": false}}'

if __name__ == "__main__":
    config = loads(CONFIG)
    print(get_path(config, "app.name"))
    print(get_path(config, "app.debug"))
