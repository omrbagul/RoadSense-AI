# RoadSense AI — Project Proposal

## Title
Multimodal Road Damage Detection and Multilingual Complaint Intelligence using Machine Learning and Deep Learning.

## Problem
Citizens may report road damage through images and short text in English, Hindi or Marathi. Manual review is slow and duplicate reports can make it difficult to understand the actual number and distribution of issues. A photo alone may not communicate location context or the citizen's concern; text alone may be vague. The project investigates whether image and text models can jointly support more consistent triage.

## Objectives
- Detect and classify visible road damage in images.
- Classify multilingual complaint text into a defined set of road-issue categories.
- Compare image-derived and text-derived categories and flag disagreements.
- Identify likely duplicate reports for reviewer confirmation.
- Produce an interpretable review-priority score or class.
- Evaluate the models independently and as a combined pipeline.

## Proposed categories
Final classes must follow the chosen dataset's annotation scheme. A preliminary mapping may include pothole, longitudinal crack, transverse crack, alligator crack and other/uncertain. Do not merge labels until their definitions have been checked.

## Research questions
1. How accurately can a compact detector identify road damage under varied image conditions?
2. How well can a multilingual text model classify short complaints in English, Hindi and Marathi?
3. Does combining visual and textual evidence improve category consistency compared with either modality alone?
4. How accurately can a similarity-based method retrieve duplicate candidates?

## Scope
Pure ML/DL and local inference. No retrieval-augmented generation, LLM-based answer generation, autonomous agents, Spark/Big Data pipeline, or paid inference API. A Streamlit app is only the demonstration layer.

## Deliverables
- Dataset inventory, licence notes and preprocessing scripts.
- Trained/evaluated image detector.
- Trained/evaluated multilingual complaint classifier or encoder-based baseline.
- Fusion and duplicate-candidate experiments.
- Explainable local demo and final evaluation report.

## Success criteria
Success is demonstrated through reproducible held-out evaluation, per-class and per-language metrics, ablation comparisons, error analysis and a clear record of limitations—not by claiming that a model is production-ready.
