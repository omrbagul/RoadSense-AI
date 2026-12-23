# ML/DL Architecture

## End-to-end flow
```text
Image + complaint + optional timestamp/location
                 |
       Input validation / privacy
            /          \
           /            \
   IMAGE BRANCH       TEXT BRANCH
   resize/normalise   language identification
   augmentation       normalisation/tokenisation
   YOLO detector      multilingual classifier/encoder
   boxes/classes      category + embedding
           \            /
            \          /
        MULTIMODAL FEATURE LAYER
        - compare predicted categories
        - compare image/text embeddings
        - mismatch and confidence features
                    |
          DUPLICATE CANDIDATE MODEL
          - cosine similarity
          - optional geo/time proximity
                    |
         EXPLAINABLE PRIORITY MODEL
         - transparent features/rules
         - calibrated ML baseline if labels exist
                    |
            Human review interface
```

## 1. Computer vision
Start with a compact pretrained architecture such as YOLOv8n and fine-tune it on a properly licensed road-damage dataset. Pretraining is only an initialisation; the final checkpoint must be trained and evaluated on road-damage labels. Keep the train/validation/test split separate by source image or scene to avoid leakage.

**Inputs:** road images. **Outputs:** bounding boxes, class labels and confidence scores.

Metrics: precision, recall, mAP@50, mAP@50:95, per-class AP and confusion/error analysis.

## 2. Multilingual NLP
Build a labelled complaint dataset in English, Hindi and Marathi. Begin with TF-IDF + linear SVM as a reproducible baseline. Compare with a locally run multilingual transformer such as MuRIL, IndicBERT or a multilingual sentence encoder, subject to language coverage, licence and hardware. Do not assume model performance without evaluation.

**Inputs:** short complaint text. **Outputs:** language (if modelled), complaint category, confidence and optionally a semantic embedding.

Metrics: macro-F1, per-class precision/recall/F1, per-language macro-F1 and confusion matrix.

## 3. Image-text consistency
Map detector classes and complaint labels to a shared, documented category taxonomy. Compare predicted categories. A mismatch should create a review flag, not automatically reject a report. An optional learned fusion classifier can be tested only after collecting enough paired, labelled examples.

## 4. Duplicate candidate retrieval
Generate image and text embeddings locally. Use cosine similarity to retrieve candidate pairs. If reliable coordinates and timestamps are available, add spatial/temporal distance as separate features. Thresholds must be selected on a labelled validation set. Similarity is a candidate signal, not proof of duplication.

## 5. Review priority
Start with a transparent rule-based baseline using verified features (damage class, model confidence, text urgency indicators, duplicate candidate status). If enough expert-labelled priority examples are collected, compare a shallow model such as Random Forest or XGBoost. Show the contributing factors and keep a human reviewer responsible for the final decision.

## 6. Ablation experiments
Compare image-only, text-only and combined predictions. Compare duplicate matching with image only, text only and combined signals. Report per-language results and confidence calibration where feasible.

## Compute strategy
Train on available local hardware or an approved free academic compute environment. Keep inference local. Record hardware, random seed, package versions, model checkpoint provenance and training configuration.
