# Module 05 — Advanced Machine Learning

Part of the [AI/ML Expert](../README.md) learning repo — Phase 05.

## Lessons

1. [Decision Tree](01_decision_tree.ipynb)
2. [Random Forest](02_random_forest.ipynb)
3. [Support Vector Machine](03_svm.ipynb)
4. [Model Evaluation & Comparison](04_model_evaluation_and_comparison.ipynb)
5. [K-Means Clustering](05_kmeans_clustering.ipynb)
6. [Hierarchical Clustering](06_hierarchical_clustering.ipynb)
7. [DBSCAN](07_dbscan.ipynb)
8. [Cluster Validation & Visualization](08_cluster_validation_and_visualization.ipynb)
9. [Project: Student Performance Indicator](09_project_student_performance_indicator.ipynb)
10. [Project: Credit Card Fraud Detection](10_project_credit_card_fraud_detection.ipynb)
11. [Project: Phishing Classifier](11_project_phishing_classifier.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

`scikit-learn`, `pandas`, `seaborn`, `scipy` — all in the base `requirements.txt`.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

- **Titanic** — reused from Module 04 (`../04-ml-for-beginners/data/titanic.csv`)
- **Student Performance** (`data/student-mat.csv`, `data/student-por.csv`) — UCI Machine Learning Repository, ~40KB, committed
- **Phishing Websites** (`data/phishing_websites.csv`) — UCI Machine Learning Repository via the `ucimlrepo` package, ~800KB, committed
- **Credit Card Fraud** — synthetic data generated in-notebook (the real Kaggle dataset requires an account; the synthetic version matches its structure and class imbalance)
