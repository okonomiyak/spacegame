import tomllib
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config.toml"

with open(CONFIG_PATH,mode='rb') as toml_file:
    CONFIG = tomllib.load(toml_file)
