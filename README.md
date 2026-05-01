# Sinhala History Answer Scorer (Offline)

AI-powered Streamlit application to score Sinhala open-ended answers for Anuradhapura history questions.

## Tech Stack
- Streamlit UI
- RAG with ChromaDB + sentence-transformers
- Ontology validation with owlready2 (OWL)
- Multi-agent pipeline (Retrieval, Ontology, Scoring, Explanation, Orchestrator)
- OLLAMA local inference with Gemma4:e4b

## Project Structure
- app.py: Streamlit app
- setup.py: one-time setup (ontology + embeddings)
- agents/: all pipeline agents
- rag/: embedding/retrieval and local KB text files
- ontology/: ontology builder and generated OWL
- questions/: questions and marking guides
- utils/: OLLAMA helpers
- benchmarks/: scoring benchmark script

## Prerequisites
- Python 3.10+
- OLLAMA installed
- Gemma4:e4b model pulled locally

## Setup (First Time)
1. Create virtual environment:
   - Windows PowerShell: `python -m venv .venv`
2. Activate environment:
   - Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `python -m pip install -r requirements.txt`
4. **IMPORTANT: Run setup with internet connection first:**
   - `python setup.py`
   - This downloads the embedding model and builds the knowledge base
5. Pull model once:
   - `ollama pull Gemma4:e4b`

## Run
1. Start OLLAMA in one terminal:
   - `ollama serve`
2. Start app in another terminal:
   - `python -m streamlit run app.py`
3. Open browser at:
   - `http://localhost:8501`

## Run Scoring Benchmark
- `python benchmarks/scoring_benchmark.py`

Expected behavior:
- Poor answer should remain in low score range.
- Medium answer should be moderate.
- Strong answer should score high.

## Troubleshooting
- OLLAMA connection error:
  - Ensure `ollama serve` is running.
  - Check model availability using `ollama list`.
- Model not found:
  - Run `ollama pull gemma4:e4b`.
- Slow first scoring call:
  - First request loads model into memory; later requests are faster.
- Streamlit launcher path error on Windows:
  - Use `python -m streamlit run app.py` instead of `streamlit run app.py`.
- Chroma issues or stale index:
  - Delete `chroma_store/` and run `python setup.py` again.

## Notes
- Runtime is fully offline after initial model/package downloads.
- Scoring is intentionally strict and normalized to criterion max marks.
