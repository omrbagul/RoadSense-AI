# Dataset Guide

## Candidate public sources
The team must inspect each source's current terms, licence, citation requirements and annotation format before downloading or redistributing data.

1. **RDD2022 / Road Damage Dataset** — project page: https://github.com/sekilab/RoadDamageDetector ; publication dataset record: https://figshare.com/articles/dataset/RDD2022_-_The_multi-national_Road_Damage_Dataset_released_through_CRDDC_2022/21431547
2. **QR4Change Pune** — dataset record: https://data.mendeley.com/datasets/zndzygc3p3/2

These are candidates, not an endorsement of unrestricted reuse. Keep a dataset card recording version, source URL, access date, licence, geography, label taxonomy and any preprocessing.

## Important data gap
Public road-image datasets generally do not provide paired citizen complaint text in English/Hindi/Marathi, verified duplicate-report pairs, priority labels, repair outcomes or complete GPS/time metadata. Those parts require a separately collected and consented sample or a clearly labelled synthetic prototype dataset. Never present synthetic examples as real citizen reports.

## Recommended layout
```text
data/
  raw/                 # downloaded data; do not commit
  processed/
    images/
    labels/
    complaints.csv
  annotations/
    class_mapping.csv
    dataset_card.md
```

YOLO detection dataset:
```text
road_damage/
  images/train/
  images/val/
  images/test/
  labels/train/
  labels/val/
  labels/test/
```

Each label text file contains one object per line:
`class_id x_center y_center width height`
Coordinates are normalised to [0, 1]. Verify class IDs against the actual dataset documentation.

## Complaint annotation schema
Suggested CSV columns:
- `record_id`: non-identifying unique ID
- `text`: complaint text
- `language`: en / hi / mr / other
- `category`: agreed road-damage category
- `duplicate_group`: reviewed group ID or blank
- `priority_label`: only if labelled by a defined review protocol
- `is_synthetic`: true/false
- `source_consent`: provenance/consent reference, not personal contact data

Have at least two annotators label a sample and resolve disagreements. Define category guidelines before annotation. Avoid storing names, phone numbers, faces, vehicle plates or exact home addresses.

## Split strategy
Use source/scene-aware train, validation and test partitions. Keep near-identical images and all reports from the same duplicate group in a single split. For NLP, stratify by class and language where sample sizes allow. Never tune thresholds on the test set.
