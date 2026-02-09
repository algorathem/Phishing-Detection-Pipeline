# AIIP 8 Technical Assessment: Phishing Detection Pipeline

## 1. Project Overview

This project implements an end-to-end machine learning pipeline to detect phishing websites based on a dataset of hosting and HTML features. The solution includes a comprehensive Exploratory Data Analysis (EDA) and a modular Python pipeline that trains and evaluates four distinct models.

### Repository Structure

* `data/`: Contains `phishing.db` (SQLite database).
* `src/`: Modular Python scripts (`data_loader.py`, `feature_engineering.py`, `model_trainer.py`, `main.py`).
* `models/`: Saved `.joblib` model artifacts for deployment.
* `results/`: Model performance reports and key findings.
* `eda.ipynb`: Task 1 Exploratory Data Analysis.
* `run.sh`: Bash script to execute the full pipeline.

---

## 2. Task 1: Key Findings from EDA

Based on the analysis in `eda.ipynb`, the following insights guided the pipeline design:

* **Aged Domain Risk:** A bimodal distribution was discovered where domains aged **0-12 months** and **35-60 months** showed higher phishing frequencies.
* **Redundancy:** High correlation was found between `NoOfURLRedirect` and `NoOfSelfRedirect`.
* **HTML Anomalies:** Phishing sites frequently exhibited extreme values in `LineOfCode` and `LargestLineLength`, suggesting the use of obfuscated scripts.

---

## 3. Task 2: Pipeline Design & Feature Engineering

### Feature Engineering Decisions

1. **Obfuscation Index:** A custom feature calculated as  to identify scripts designed to hide malicious payloads.
2. **Domain Age Binning:** Continuous `DomainAgeMonths` was binned into an `AgeCategory` to capture the non-linear risk spikes identified in EDA.
3. **Total Redirects:** Combined `NoOfURLRedirect` and `NoOfSelfRedirect` into a single feature to reduce dimensionality and noise.

### Model Selection & Evaluation

Four models were selected to compare linear and ensemble-based approaches:

| Model | Accuracy | F1-Score | Suitability |
| --- | --- | --- | --- |
| **Random Forest** | 0.85 | 0.86 | Best at handling non-linear features. |
| **XGBoost** | 0.85 | 0.86 | Highly efficient and accurate. |
| **LightGBM** | 0.85 | 0.86 | Optimized for speed and low-latency. |
| **Logistic Regression** | 0.75 | 0.77 | Baseline; proved data is non-linear. |

---

## 4. Deployment Considerations

For a real-time browser extension, **LightGBM** or **XGBoost** are recommended due to their high F1-scores and efficient inference times. While **Logistic Regression** is slightly less accurate, its minimal memory footprint makes it a viable candidate for extremely resource-constrained environments.

---

## 5. Instructions to Run

```bash
bash run.sh

```

---

### Final Submission Checklist

* [ ] `run.sh` is in the root and executable.
* [ ] `requirements.txt` includes `xgboost`, `lightgbm`, and `joblib`.
* [ ] `results/model_performance_report.txt` is present.
* [ ] `models/` folder contains your saved `.joblib` files.
