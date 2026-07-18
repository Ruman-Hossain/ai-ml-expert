# Track 1 — Generative AI

Part of the [AI/ML Expert](../README.md) learning repo — Generative AI Track.

## Lessons

1. [GenAI Ecosystem & Model Types](01_genai_ecosystem_and_model_types.ipynb)
2. [LLM Fundamentals: Tokens, Embeddings, Transformers](02_llm_fundamentals_tokens_embeddings_transformers.ipynb)
3. [LangChain Fundamentals & Architecture](03_langchain_fundamentals_and_architecture.ipynb)
4. [Prompts, Chains, Runnables & Output Parsing](04_prompts_chains_runnables_output_parsing.ipynb)
5. [Documents, Embeddings, Vector Stores & Retrievers](05_documents_embeddings_vectorstores_retrievers.ipynb)
6. [RAG Pipelines](06_rag_pipelines.ipynb)
7. [Gemini API with Python](07_gemini_api_with_python.ipynb)
8. [LangChain Apps: PDF Chat & Document QA](08_langchain_apps_pdf_chat_document_qa.ipynb)
9. [GenAI Apps: Text, Chatbots, Vision](09_genai_apps_text_chatbots_vision.ipynb)
10. [Tools, Agents & Autonomous Workflows](10_tools_agents_autonomous_workflows.ipynb)
11. [Local LLMs with Ollama](11_local_llms_with_ollama.ipynb)
12. [Deployment: Streamlit / Gradio](12_deployment_streamlit_gradio.ipynb)
13. [Project: End-to-End GenAI App](13_project_end_to_end_genai_app.ipynb)

## Setup

This module uses the shared environment defined at the repo root.

```bash
# from the repo root
python -m venv .venv
.venv\Scripts\activate       # Windows (use `source .venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
```

### Module-specific requirements

`langchain`, `langchain-community`, `langchain-google-genai`, `langchain-ollama`, `langchain-huggingface`, `google-genai`, `sentence-transformers`, `faiss-cpu`, `pypdf`, `fpdf2`, `streamlit`, `gradio`, `python-dotenv` — all in `requirements.txt`.

### Additional setup

**1. Gemini API key** (needed for notebooks 2, 7, 9, 13):
- Get a free key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
- Copy `.env.example` (repo root) to `.env` and fill in `GOOGLE_API_KEY=your-key-here`
- `.env` is git-ignored — your key is never committed

**2. Ollama** (needed for notebooks 3, 4, 6, 8, 10, 11, 12, 13 — runs a real LLM locally, no API key needed):
- Install from [ollama.com](https://ollama.com) (or `winget install Ollama.Ollama` on Windows)
- Pull the models used in this track:
```bash
ollama pull qwen2.5:0.5b
ollama pull smollm2:135m
```
- Ollama runs as a background service on `localhost:11434` — no need to start it manually after install.

## Running

```bash
jupyter notebook
```

Then open any notebook listed above. They're numbered in learning order, but each is self-contained and can also be run independently.

## Datasets

No committed datasets — this track generates small sample PDFs and documents in-notebook (via `fpdf2`) rather than depending on external files.
