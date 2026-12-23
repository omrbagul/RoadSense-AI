from pathlib import Path

from scripts.validate_yolo_dataset import validate_config


def test_missing_config_paths_are_reported(tmp_path: Path) -> None:
    config = tmp_path / "dataset.yaml"
    config.write_text(
        "path: ./missing\ntrain: images/train\nval: images/val\nnames:\n  0: pothole\n",
        encoding="utf-8",
    )
    errors = validate_config(config)
    assert any("train path does not exist" in error for error in errors)
    assert any("val path does not exist" in error for error in errors)
