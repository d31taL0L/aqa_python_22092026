import json
from pathlib import Path
import logging

logger = logging.getLogger("json_validator")


def validate_json_files(folder_path):
    for item in Path(folder_path).iterdir():
        if item.suffix == ".json":
            try:
                with open(item, "r", encoding="utf-8") as f:
                    json.load(f)
            except json.JSONDecodeError:
                logger.error(f"Not valid: {item.name}")


if __name__ == "__main__":
    logging.basicConfig(filename="json_voloshyn.log",
                        filemode="w",
                        encoding="utf-8",
                        level=logging.ERROR,
                        format="%(asctime)s - %(levelname)s - %(message)s")

    validate_json_files("ideas_for_test/work_with_json")