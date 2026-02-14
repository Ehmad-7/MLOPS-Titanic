# MLOps Assignment — Titanic Pipeline Automation

## 📌 Overview

This project implements an end-to-end Machine Learning pipeline for the Titanic Survival dataset.
The entire workflow is fully automated using GNU Make.

All stages including dependency installation, data download, preprocessing,
feature engineering, model training, prediction, and evaluation are executed
using a single command:

    make all

No manual execution of Python scripts is required.

---

## 🛠 Technologies Used

- Python
- GNU Make
- pandas
- numpy
- scikit-learn
- joblib
- matplotlib

---

## 📂 Project Structure

mlops-titanic/
│
├── Makefile
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── features/
├── models/
├── results/
│
└── src/
    ├── download.py
    ├── preprocess.py
    ├── features.py
    ├── train.py
    ├── predict.py
    └── evaluate.py

---

## 🔁 Pipeline Workflow

The pipeline follows this dependency order:

setup → download-data → preprocess → features → train → predict → evaluate

Each stage produces outputs that are consumed by the next stage.

---

## 🚀 How to Run

Clone the repository and run:

    make all

This will:

1. Install dependencies
2. Download Titanic dataset
3. Preprocess data
4. Perform feature engineering
5. Train Random Forest model
6. Generate predictions
7. Compute evaluation metrics

---

## 🧹 Clean Generated Files

To remove generated artifacts:

    make clean

---

## 📊 Example Execution Output

Below is the output generated when running `make all`:

    python src/preprocess.py
    Preprocessing completed.
    python src/features.py
    Feature engineering completed.
    python src/train.py
    Model trained and saved.
    python src/predict.py
    Predictions generated.
    python src/evaluate.py
    Evaluation completed.

---

## 📈 Evaluation Metrics

Evaluation metrics are automatically saved in:

    results/metrics.txt

Metrics include:
- Accuracy
- Precision
- Recall
- F1 Score

---

## ✅ Reproducibility

The project has been tested to run successfully on a clean system using:

    make all

All required outputs are automatically generated.

---

## 🎓 Academic Integrity

This project was developed individually as part of the MLOps assignment.
