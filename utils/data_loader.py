import json
from pathlib import Path


TEST_DATA_DIR = Path(__file__).resolve().parents[1] / "test_data"


def load_test_data(filename):
    file_path = TEST_DATA_DIR / filename

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)