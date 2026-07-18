# Module 00 — Mathematics for ML

Part of the [AI/ML Expert](../README.md) learning repo — Phase 00.

## Lessons

1. [Scalars, Vectors & Matrices](01_scalars_vectors_matrices.ipynb)
2. [Linear Equations & Linear Systems](02_linear_equations_and_systems.ipynb)
3. [Derivatives & Gradients](03_derivatives_and_gradients.ipynb)
4. [Gradient Descent](04_gradient_descent.ipynb)
5. [Probability Fundamentals](05_probability_fundamentals.ipynb)
6. [Random Variables & Distributions](06_random_variables_and_distributions.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

None beyond the base `requirements.txt` (`numpy`, `matplotlib`, `sympy`, `scipy`).

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

No external datasets — all examples use synthetic/generated data.
