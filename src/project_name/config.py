from pathlib import Path

import yaml


# Project directories
ROOT_DIR = Path(__file__).resolve().parents[2]

CONFIG_DIR = ROOT_DIR / "configs"
DATA_DIR = ROOT_DIR / "data"
REPORTS_DIR = ROOT_DIR / "reports"


# Load configuration
def load_config(path: Path = CONFIG_DIR / "config.yaml") -> dict:
    with path.open(encoding="utf-8") as file:
        return yaml.safe_load(file) or {}
