from __future__ import annotations

import argparse
from pathlib import Path

import yaml
from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a road-damage YOLO detector.")
    parser.add_argument("--data", type=Path, default=Path("configs/road_damage.yaml"))
    parser.add_argument("--model", default="yolov8n.pt", help="Pretrained initialisation or local checkpoint.")
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--device", default=None, help="Examples: 0, cpu. Leave unset for auto.")
    args = parser.parse_args()

    config = yaml.safe_load(args.data.read_text(encoding="utf-8"))
    if not config.get("names"):
        raise ValueError("Dataset YAML must define class names.")

    model = YOLO(args.model)
    model.train(
        data=str(args.data),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        project="runs/road_damage",
        name="baseline",
    )


if __name__ == "__main__":
    main()
