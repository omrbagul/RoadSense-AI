# Experiment Plan

## Phase 1 — Data audit
- Confirm dataset licences, versions, geography and label definitions.
- Count samples per class and identify corrupted/duplicate images.
- Create source-aware train/validation/test splits.
- Record language and category distributions for complaint text.
- Keep personal data out of the research dataset.

## Phase 2 — Vision baseline
- Train a compact YOLO detector.
- Compare image size and augmentation settings.
- Track precision, recall, mAP@50 and mAP@50:95.
- Report per-class AP, false positives and false negatives.

## Phase 3 — NLP baseline
- Create a reviewed multilingual complaint dataset.
- Baseline: TF-IDF + LinearSVC.
- Candidate deep model: locally fine-tuned MuRIL / IndicBERT or another documented multilingual model.
- Report macro-F1 and per-language metrics; inspect code-mixed and spelling-variant errors.

## Phase 4 — Multimodal and duplicate experiments
- Establish image-only and text-only category predictions.
- Compare consistency flags and a late-fusion baseline on paired examples.
- Retrieve duplicate candidates using cosine similarity over image/text embeddings.
- Select thresholds on validation data; report precision, recall and F1 on test data.

## Phase 5 — Priority model
- Start with an explainable rule-based baseline.
- Define priority labels with mentor/domain guidance.
- Train a shallow classifier only if enough reliable labelled data exists.
- Report macro-F1, confusion matrix and feature contribution/ablation.

## Phase 6 — Demo and reproducibility
- Integrate trained local models in Streamlit.
- Display uncertainty and warnings.
- Record Python/package versions, seeds, hardware, dataset provenance and model checkpoints.
- Run unit tests and document known limitations.

## Results table template
| Component | Dataset / split | Metric | Result |
|---|---|---|---|
| Detector | To be filled | mAP@50 | Pending |
| Detector | To be filled | mAP@50:95 | Pending |
| NLP overall | To be filled | Macro-F1 | Pending |
| NLP English | To be filled | Macro-F1 | Pending |
| NLP Hindi | To be filled | Macro-F1 | Pending |
| NLP Marathi | To be filled | Macro-F1 | Pending |
| Duplicate matching | To be filled | Precision / Recall / F1 | Pending |
| Fusion | To be filled | Macro-F1 / consistency | Pending |

Do not enter estimated or invented values. All results must come from recorded runs.
