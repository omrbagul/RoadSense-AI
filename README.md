# RoadSense AI
## Multimodal Road Damage Detection and Multilingual Complaint Intelligence

**CDAC PGCP-BDA project | Pure Machine Learning and Deep Learning**

RoadSense AI is an academic prototype that combines road-damage computer vision with multilingual complaint understanding to help organise and prioritise citizen-reported road issues.

> **Project scope:** supervised machine learning, deep learning, computer vision and multilingual NLP. No RAG, LLM, AI agents, Big Data/Spark, paid APIs or hosted inference services.

## Problem statement
Road defects are reported through photographs and short text messages, often in different languages. Reports may describe the same defect, contain incomplete information, or use different words for the same issue. A useful system should analyse the image and complaint together, identify likely damage, understand the report language and meaning, detect possible duplicates, and provide an explainable review priority.

## Proposed solution
1. **Image understanding:** detect and classify visible road damage from uploaded images using a project-trained object-detection model.
2. **Multilingual complaint understanding:** preprocess English, Hindi and Marathi complaints; predict complaint category and encode semantic meaning using a multilingual NLP model.
3. **Image-text consistency:** compare the visual prediction with the complaint category and flag mismatches for human review.
4. **Duplicate candidate matching:** compare image and text representations; optionally use location and time when available.
5. **Explainable prioritisation:** estimate a review-priority level from transparent features such as damage class, model confidence, complaint urgency cues and duplicate status. This is decision support, not an emergency dispatch system.
6. **Demo:** provide a local Streamlit interface for image and text input.

## Architecture
`Citizen image + complaint (EN / HI / MR)`
→ image preprocessing → trained object detector
→ text cleaning / language handling → multilingual text classifier or encoder
→ multimodal consistency + duplicate candidate scoring
→ explainable review-priority output
→ human verification dashboard.

See [ML architecture](docs/ML_ARCHITECTURE.md), [datasets](docs/DATASETS.md), and [experiment plan](docs/EXPERIMENT_PLAN.md).

## Technology
- Python, OpenCV, NumPy, pandas
- PyTorch and Ultralytics YOLO (trained on a documented road-damage dataset)
- Hugging Face Transformers / Sentence Transformers for locally run multilingual NLP experiments
- scikit-learn for baselines, metrics and classical models
- Streamlit for the local demonstration
- pytest for tests

## Repository status
This repository contains the proposal, data preparation guidance, training scaffold and demo scaffold. **No RoadSense-specific trained weights or validated multilingual model are included yet.** The team must obtain permitted datasets, verify their labels and licences, train models, evaluate them and record results before claiming model performance.

## Quick start
Python 3.10–3.12 is recommended.

```bash
git clone https://github.com/omrbagul/RoadSense-AI.git
cd RoadSense-AI
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The demo will show an informative message until a project-trained detector is placed at `models/road_damage_best.pt`.

## Train a detector
1. Download a dataset whose licence permits your intended academic use.
2. Convert/organise annotations into the YOLO format described in [datasets guide](docs/DATASETS.md).
3. Update `configs/road_damage.yaml` with the verified dataset paths and class names.
4. Validate the configuration:
   ```bash
   python scripts/validate_yolo_dataset.py --data configs/road_damage.yaml
   ```
5. Train:
   ```bash
   python scripts/train_detector.py --data configs/road_damage.yaml --model yolov8n.pt --epochs 50
   ```
6. Evaluate on a held-out test set and document precision, recall, mAP@50 and mAP@50:95.

## Evaluation principles
- Split by source/scene where possible to reduce near-duplicate leakage.
- Report per-class detection metrics and confusion patterns.
- Report NLP macro-F1 overall and separately for English, Hindi and Marathi.
- Evaluate duplicate matching with precision, recall and F1 on manually reviewed pairs.
- Do not treat synthetic complaint text as real-world evidence.
- Keep a human in the loop for final decisions.

## Ethics and limitations
Predictions can be wrong, especially in poor lighting, rain, occlusion and unfamiliar road conditions. Language models may perform unevenly across languages and dialects. Do not use this prototype for automated penalties, emergency dispatch or final repair decisions. Minimise personal data, remove faces/vehicle identifiers where practical, and document dataset permissions.

## Team
CDAC PGCP-BDA academic project. Team members, mentor and final dataset/model details will be added after confirmation.
