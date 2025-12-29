# Speech-Based Depression Detection System

## Project Overview
This repository presents the **documentation and conceptual workflow** for a Speech-Based Depression Detection system developed as part of an academic dissertation. The project focuses on analysing speech signals to identify depressive patterns using machine learning, acoustic feature extraction, and fairness-aware evaluation techniques.

⚠️ **Note:** This repository does **not** contain executable scripts or datasets. It is intentionally structured to document the methodology, experimental design, and system architecture rather than provide runnable code.

---

## Project Objectives

- Analyse speech-based biomarkers associated with depression
- Extract meaningful acoustic features from raw audio signals
- Evaluate robustness under different noise conditions
- Address fairness across demographic groups
- Present a reproducible and well-documented research workflow

---

## Dataset Information

### Dataset Used
**DAIC-WOZ (Distress Analysis Interview Corpus – Wizard of Oz)**

Official Source:
https://dcapswoz.ict.usc.edu/wwwdaicwoz/

### Dataset Description
The dataset includes:
- Clinical interview recordings (.wav)
- PHQ-8 depression severity scores
- Demographic metadata

Due to ethical, privacy, and licensing restrictions, the dataset is **not publicly redistributed** and is therefore **not included** in this repository.

---

## Data Access and Processing

The dataset was accessed through the official DAIC-WOZ portal and processed using **King’s College London High Performance Computing (HPC)** infrastructure.

Processing steps included:
1. Audio preprocessing and normalization
2. MFCC feature extraction
3. Noise augmentation (fan, street, and TV noise)
4. Feature normalization and structuring

Processed features were later transferred locally for analysis and experimentation.

---

## System Architecture

```
Raw Audio Input (.wav)
        ↓
Audio Preprocessing
        ↓
MFCC Feature Extraction
        ↓
Noise Augmentation
        ↓
Feature Engineering
        ↓
Machine Learning Model
        ↓
Depression Prediction
```

---

## Feature Engineering

- 39 MFCC features (static, delta, delta-delta)
- Noise-augmented versions of audio signals
- Standardized feature scaling

These features help improve robustness under real-world acoustic conditions.

---

## Model Description

The system uses a **LightGBM classifier**, selected for its:
- Efficiency with structured features
- Strong generalization performance
- Capability to handle non-linear decision boundaries

The model was trained using stratified splits to maintain label balance.

---

## Fairness & Ethical Considerations

To ensure ethical AI practices, the following were evaluated:

- Gender-based performance variation
- Fairness metrics such as demographic parity
- Bias mitigation through balanced data representation

The goal was to minimize unfair bias while maintaining predictive performance.

---

## Evaluation

Model evaluation considered:
- Accuracy
- Precision and recall
- Robustness under noise
- Fairness across demographic groups

Results demonstrated consistent performance across multiple experimental conditions.

---

## Deployment Overview

A prototype application was developed using **Streamlit** to demonstrate real-time inference capabilities. The deployment focuses on:

- User-friendly interaction
- Secure local inference
- No storage of user audio

The application is documented but not included in this repository.

---

## What This Repository Contains

- Project documentation
- System architecture description
- Experimental methodology
- Research findings

---

## What This Repository Does NOT Contain

- Raw audio data
- Trained model weights
- Feature files
- Any personally identifiable data

---

## Future Work

- Multimodal learning (audio + text)
- Real-time deployment using FastAPI
- Expanded fairness analysis
- Integration with cloud platforms

---

## Author

**Ritika Bajaj**  
MSc Data Science  
King’s College London

---

## License

This project is provided strictly for academic and research purposes. Dataset usage complies with the original DAIC-WOZ license agreement.
