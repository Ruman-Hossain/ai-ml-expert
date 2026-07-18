# Module 04 — Machine Learning for Beginners

Part of the [AI/ML Expert](../README.md) learning repo — Phase 04.

## Lessons

1. [Descriptive Statistics Fundamentals](01_descriptive_statistics_fundamentals.ipynb)
2. [Data Distribution Analysis](02_data_distribution_analysis.ipynb)
3. [EDA & Data Cleaning](03_eda_and_data_cleaning.ipynb)
4. [Feature Relationships](04_feature_relationships.ipynb)
5. [Feature Engineering Basics](05_feature_engineering_basics.ipynb)
6. [Linear Regression](06_linear_regression.ipynb)
7. [Multiple & Polynomial Regression](07_multiple_and_polynomial_regression.ipynb)
8. [Logistic Regression](08_logistic_regression.ipynb)
9. [K-Nearest Neighbours](09_knn.ipynb)
10. [Naive Bayes](10_naive_bayes.ipynb)
11. [Project: End-to-End Regression & Deployment](11_project_end_to_end_regression_and_deployment.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

`scikit-learn`, `pandas`, `matplotlib`, `seaborn`, `joblib` — all in the base `requirements.txt`.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

**Titanic dataset** (`data/titanic.csv`, ~60KB, committed) — sourced from a well-known public mirror of the original Kaggle Titanic competition data, used across the EDA/feature-engineering/classification notebooks.
