# Track 1 — NLP

Part of the [AI/ML Expert](../README.md) learning repo — NLP Track.

## Lessons

1. [NLP Roadmap & Terminologies](01_nlp_roadmap_and_terminologies.ipynb)
2. [NLP Pipeline & Text Preprocessing](02_nlp_pipeline_and_text_preprocessing.ipynb)
3. [One-Hot Encoding & Bag of Words](03_one_hot_encoding_and_bow.ipynb)
4. [Tokenization](04_tokenization.ipynb)
5. [TF-IDF](05_tfidf.ipynb)
6. [Word Embeddings & Word2Vec Theory](06_word_embeddings_word2vec_theory.ipynb)
7. [Word2Vec Implementation (from scratch, PyTorch)](07_word2vec_from_scratch.ipynb)
8. [POS Tagging & NER](08_pos_tagging_and_ner.ipynb)
9. [Project: Spam Detection](09_project_spam_detection.ipynb)
10. [Project: Sentiment Analysis](10_project_sentiment_analysis.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

`nltk`, `scikit-learn` — in the base `requirements.txt`.

### Additional setup

This module needs several NLTK data packages downloaded once:

```python
import nltk
for pkg in ['punkt', 'punkt_tab', 'stopwords', 'wordnet', 'omw-1.4',
            'averaged_perceptron_tagger', 'averaged_perceptron_tagger_eng',
            'maxent_ne_chunker', 'maxent_ne_chunker_tab', 'words']:
    nltk.download(pkg)
```

Note: `gensim` (listed in the original curriculum for Word2Vec) has no prebuilt wheel for Python 3.14 at time of writing — notebook 7 implements Word2Vec from scratch with PyTorch instead.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

- **SMS Spam Collection** (`data/SMSSpamCollection.tsv`) — UCI Machine Learning Repository, ~480KB, committed
- **Sentiment140 sample** — reused from `../07-cnn-and-rnn/data/tweets_sentiment_sample.csv`
