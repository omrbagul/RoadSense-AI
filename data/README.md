# Data directory

Keep downloaded datasets out of Git. The `.gitignore` excludes `data/raw/` and `data/processed/`.

Place your YOLO-formatted dataset under `data/road_damage/` with `images/{train,val,test}` and `labels/{train,val,test}`. Update `configs/road_damage.yaml` after verifying the actual dataset taxonomy. See [dataset guide](../docs/DATASETS.md).
