# Agentic RAG Research Assistant

Week 12 assignment: an independent implementation inspired by the [course starter repository](https://github.com/furkhan67/agentic_rag_app-perplexity-clone-). The included knowledge base is original educational sample text, not a copy of the starter PDF. It focuses on AI, RAG and agent evaluation.

## Features
- Task 1: FAISS similarity search and PCA visualization in `analysis.ipynb`.
- Task 2: baseline and extended knowledge bases, rebuilt indices, and test queries.
- Task 3: Tavily-enabled Trend Analyst agent in `agents.py`.
- Task 4: Report Generator agent and Markdown export.
- Extras: chunk-size/overlap comparison, Streamlit interface and Docker deployment.

The system uses local Hugging Face embeddings instead of paid OpenAI embeddings, so local retrieval needs no API key. First use downloads the embedding model. Groq and Tavily keys are required for live multi-agent research. The model name is configurable because provider model availability may change.

## Setup (Windows CMD, Python 3.11)
```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```
Edit `.env` with keys from https://console.groq.com/keys and https://app.tavily.com/. Do not commit `.env`. If the default model is unavailable, choose a currently supported Groq model capable of tool calling and set `GROQ_MODEL=groq/<model-id>`.

```cmd
python -m jupyter notebook analysis.ipynb
python -m streamlit run app.py
```
Run notebook cells in order. Without keys, the live research cell explicitly skips; complete it after configuring credentials. In Streamlit, use local retrieval first, then Full agent research. Markdown is downloadable after a successful live run.

## Docker
```cmd
docker build -t agentic-rag .
docker run --rm --env-file .env -p 8503:8501 agentic-rag
```
Open http://localhost:8503. Docker build/model download may require considerable disk space and internet access.

## Evaluation and limitations
Notebook reports actual results when executed; no fabricated outputs are included. The tiny labeled query set is illustrative, not a benchmark. PCA is a projection, not proof of retrieval quality. Web excerpts may be stale or misleading; the critic is an LLM and cannot guarantee correctness. Review citations manually. External API calls can incur charges. User questions and retrieved evidence are sent to Groq in full research mode; questions are sent to Tavily. Do not index confidential material for external processing.

## Submission
Run all cells and save `analysis.ipynb` with outputs. Verify the app, then commit files to GitHub (excluding keys, caches and generated outputs). Submit the repository URL in the course portal.
