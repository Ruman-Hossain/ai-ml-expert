# Track 1 — Large Language Models

Part of the [AI/ML Expert](../README.md) learning repo — LLM Track.

## Lessons

1. [NLP → LLM Evolution](01_nlp_to_llm_evolution.ipynb)
2. [Introduction to Transformers](02_intro_to_transformers.ipynb)
3. [Self-Attention & Multi-Head Attention (from scratch)](03_self_attention_and_multihead_attention.ipynb)
4. [Positional Encoding & Layer Normalization](04_positional_encoding_and_layer_norm.ipynb)
5. [Transformer Encoder–Decoder Architecture](05_transformer_encoder_decoder_architecture.ipynb)
6. [Seq2Seq Architecture](06_seq2seq_architecture.ipynb)
7. [Transformer Language Models & Text Generation](07_transformer_language_models_and_text_generation.ipynb)
8. [LLM Applications & Deployment](08_llm_applications_and_deployment.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

PyTorch (CPU build, see Module 06's note), `sympy` — both in `requirements.txt`.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

No new downloads — notebook 7 reuses the Tiny Shakespeare corpus from `../07-cnn-and-rnn/data/tiny_shakespeare.txt` to directly compare a from-scratch GPT-style model against Phase 07's LSTM on identical data.
