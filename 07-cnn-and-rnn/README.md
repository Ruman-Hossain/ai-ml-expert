# Module 07 — CNN & RNN

Part of the [AI/ML Expert](../README.md) learning repo — Phase 07.

## Lessons

1. [Activation Functions](01_activation_functions.ipynb)
2. [CNN Foundations & Architecture Math](02_cnn_foundations_and_architecture_math.ipynb)
3. [CNN in PyTorch](03_cnn_in_pytorch.ipynb)
4. [Data Augmentation & Pretrained Models](04_data_augmentation_and_pretrained_models.ipynb)
5. [Intro to RNN & Forward Propagation](05_intro_to_rnn_and_forward_propagation.ipynb)
6. [RNN Types & Data Handling in PyTorch](06_rnn_types_and_data_handling_in_pytorch.ipynb)
7. [Advanced RNN / Bidirectional RNN](07_advanced_rnn_bidirectional.ipynb)
8. [LSTM & GRU](08_lstm_and_gru.ipynb)
9. [Hyperparameter Tuning](09_hyperparameter_tuning.ipynb)
10. [Self-Attention & Scaled Dot-Product Attention](10_self_attention_and_scaled_dot_product.ipynb)
11. [Transformers: Encoder, Decoder, Inference](11_transformers_encoder_decoder_and_inference.ipynb)
12. [Project: Hate Speech Detection (BERT)](12_project_hate_speech_detection_bert.ipynb)
13. [Project: Skin Lesion Classification](13_project_skin_lesion_classification.ipynb)
14. [Project: Sentiment Analysis of Tweets](14_project_sentiment_analysis_tweets.ipynb)
15. [Project: Text Generation](15_project_text_generation.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

PyTorch (CPU build) — see Module 06's note. Also uses `Pillow` (image handling), already in `requirements.txt`.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

- **CIFAR-10** — auto-downloaded by `torchvision.datasets.CIFAR10` on first run (not committed)
- **Hate speech** (`data/hate_speech_labeled_data.csv`) — Davidson et al.'s public research dataset, ~2.5MB, committed
- **Tiny Shakespeare** (`data/tiny_shakespeare.txt`) — the standard char-RNN reference corpus, ~1.1MB, committed
- **Sentiment140 sample** (`data/tweets_sentiment_sample.csv`) — a 40K-tweet stratified sample from Stanford's official dataset, ~3MB, committed
- **Skin lesion sample** (`data/skin_lesion_sample/`, `data/HAM10000_metadata.csv`) — a real, balanced 416-image sample (resized) from the HAM10000 dataset (Harvard Dataverse), ~1.8MB, committed. The full ~2.7GB image set is *not* committed; see the notebook for how the sample was extracted.
