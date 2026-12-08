import json
from pathlib import Path

DATA_DIR = Path("data")


def validate_json_files():
    if not DATA_DIR.exists():
        print(f"[ERROR] '{DATA_DIR}' directory not found.")
        return False

    json_files = list(DATA_DIR.rglob("*.json"))
    if not json_files:
        print(f"[WARNING] No JSON files found inside '{DATA_DIR}'.")
        return True

    all_valid = True
    for file_path in json_files:
        try:
            with file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)

            if not data:
                print(f"[WARNING] {file_path} is valid JSON, but it is empty.")
            else:
                item_count = len(data) if isinstance(data, (list, dict)) else 1
                print(f"[OK] {file_path} passed syntax check ({item_count} top-level entries).")

        except json.JSONDecodeError as e:
            print(f"[FAIL] {file_path} has invalid JSON at line {e.lineno}, col {e.colno}: {e.msg}")
            all_valid = False

    return all_valid


if __name__ == "__main__":
    print("Running SWYNEX data validation...")
    success = validate_json_files()
    if success:
        print("All checks completed successfully.")
    else:
        raise SystemExit(1)
