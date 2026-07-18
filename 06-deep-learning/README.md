# Module 06 — Deep Learning

Part of the [AI/ML Expert](../README.md) learning repo — Phase 06.

## Lessons

1. [Deep Learning Fundamentals](01_deep_learning_fundamentals.ipynb)
2. [PyTorch Tensors & Autograd](02_pytorch_tensors_and_autograd.ipynb)
3. [Perceptron & Loss Functions](03_perceptron_and_loss_functions.ipynb)
4. [MLP Architecture & Forward Propagation](04_mlp_architecture_and_forward_propagation.ipynb)
5. [Backpropagation](05_backpropagation.ipynb)
6. [Optimization Techniques (Momentum, AdaGrad, RMSProp, Adam)](06_optimization_techniques.ipynb)
7. [Regularization Methods (L1/L2, Dropout)](07_regularization_methods.ipynb)
8. [Normalization & Stability](08_normalization_and_stability.ipynb)
9. [Training Challenges](09_training_challenges.ipynb)
10. [Project: MNIST Digit Recognition](10_project_mnist_digit_recognition.ipynb)
11. [Project: Customer Churn Prediction](11_project_customer_churn_prediction.ipynb)
12. [Project: House Price Prediction](12_project_house_price_prediction.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

**PyTorch (CPU build)** — not on PyPI's default index, install with:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

(already listed in `requirements.txt`, but `pip install -r requirements.txt` alone may not resolve the correct CPU wheel on every platform — run the command above explicitly if you hit issues).

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

- **MNIST** — auto-downloaded by `torchvision.datasets.MNIST` on first run (not committed, `.gitignore`d)
- **Telco Customer Churn** (`data/Telco-Customer-Churn.csv`) — IBM's official sample dataset, ~970KB, committed
- **Ames Housing** (`data/AmesHousing.txt`) — official academic source (Journal of Statistics Education), ~960KB, committed
