import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ASSETS_FILE = DATA_DIR / "assets.json"


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not ASSETS_FILE.exists():
        save_assets([])


def load_assets():
    initialize_storage()

    try:
        with ASSETS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Asset data must be a list.")

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Asset data could not be read.")
        return []


def save_assets(assets):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    temporary_file = ASSETS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(assets, file, indent=4)

    temporary_file.replace(ASSETS_FILE)
