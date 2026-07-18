# Module 02 — AI Programming with Python

Part of the [AI/ML Expert](../README.md) learning repo — Phase 02.

## Lessons

1. [Functions & Functional Programming](01_functions_and_functional_programming.ipynb)
2. [OOP: Classes & Objects](02_oop_classes_and_objects.ipynb)
3. [Inheritance & Polymorphism](03_inheritance_and_polymorphism.ipynb)
4. [Encapsulation & Abstraction](04_encapsulation_and_abstraction.ipynb)
5. [File Handling](05_file_handling.ipynb)
6. [Exceptions & Error Handling](06_exceptions_and_error_handling.ipynb)
7. [Project: Movie Script Generator](07_project_movie_script_generator.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

None beyond the base `requirements.txt` (standard library only).

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

No external datasets. The Movie Script Generator project writes a small sample output file (`movie_script_sample_output.txt`) into this folder when run.
