from __future__ import annotations

import argparse
from pathlib import Path

import yaml


def validate_config(config_path: Path) -> list[str]:
    errors: list[str] = []
    config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    root = (config_path.parent / config.get("path", ".")).resolve()

    names = config.get("names")
    if not isinstance(names, (dict, list)) or not names:
        errors.append("Config must define non-empty class names under 'names'.")

    for split in ("train", "val", "test"):
        value = config.get(split)
        if not value:
            if split == "test":
                continue
            errors.append(f"Missing required '{split}' image path.")
            continue
        candidate = (root / value).resolve()
        if not candidate.exists():
            errors.append(f"{split} path does not exist: {candidate}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a YOLO dataset YAML.")
    parser.add_argument("--data", type=Path, default=Path("configs/road_damage.yaml"))
    args = parser.parse_args()

    errors = validate_config(args.data)
    if errors:
        print("Dataset configuration has problems:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Configuration looks structurally valid: {args.data}")
    print("Reminder: verify class IDs/names against the dataset's official annotations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
