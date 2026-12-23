# Implementation Status

This repository is an initial academic scaffold, not a completed trained system.

## Available now
- Project proposal and pure ML/DL architecture.
- Dataset and annotation guidance.
- YOLO dataset configuration template and validation script.
- YOLO training entry point.
- Streamlit UI scaffold with safe messaging when weights are absent.
- Basic unit test.

## Not implemented / not validated yet
- A project-trained road-damage checkpoint.
- Complaint dataset and multilingual text classifier.
- Image-text fusion model.
- Duplicate-pair dataset and matching evaluation.
- Labelled priority model.
- End-to-end evaluation on a held-out dataset.

## Recommended team sequence
1. Mentor approves scope and final target classes.
2. Team selects dataset and verifies licence/annotations.
3. One member owns data preparation and detector training.
4. One member builds multilingual complaint annotations and NLP baselines.
5. Integrate consistency and duplicate-candidate scoring.
6. Evaluate, document limitations and complete demo.

Do not claim accuracy or completed features until experiments are run and results are recorded.
