# Brand Intelligence Tool

An AI-powered brand analysis tool that combines a RAG (Retrieval-Augmented Generation) pipeline with an experimental multi-agent research layer, built with LangChain, LangGraph, FAISS, and Gemini.

## What it does

**Core RAG pipeline:** Upload a brand document (PDF) and get structured, AI-generated brand analysis across seven dimensions:
- Keller CBBE score and verdict
- Kapferer Brand Identity Prism mapping
- UVP clarity and test results
- Brand Voice score
- Emotional resonance analysis
- Content recommendations (Instagram, bio, menu copy)
- Reality gap analysis

**Multi-agent extension (in progress):** A four-agent LangGraph system that extends the tool beyond static PDF analysis into live brand monitoring:
- **Scout** — searches the web (via Tavily) for current brand mentions and market signals
- **Analyst** — synthesizes findings against the brand's existing profile
- **Watcher** — tracks changes across runs using SQLite snapshot persistence
- **Reporter** — compiles findings into a structured output

## Status

- ✅ **RAG pipeline** — functional, tested on real brand decks via Google Colab
- 🚧 **Multi-agent extension** — implemented (agents, LangGraph orchestration, Tavily integration, SQLite persistence, CLI entry point in `main.py`), but not yet verified end-to-end. Treat as a work-in-progress research layer, not production-ready.

## Stack

- LangChain + LangChain-Google-GenAI
- LangGraph (multi-agent orchestration)
- Gemini 2.5 Flash (LLM) + Gemini Embedding 001 (embeddings)
- FAISS vector store
- Tavily Search API
- SQLite (snapshot persistence)
- PyPDFLoader

## How to run

**RAG pipeline (stable):**
1. Open `BrandAI.ipynb` in Google Colab
2. Mount your Google Drive
3. Add your Gemini API key from [aistudio.google.com](https://aistudio.google.com)
4. Place your brand PDF in Google Drive and update the path in Cell 3
5. Run all cells

**Multi-agent extension (experimental):**
- Code lives in `agents/`, `graph/`, `tools/`, `config/`
- Entry point is `main.py` — CLI usage is still being finalized and verified; check back or open an issue if you'd like to try it early

## Roadmap

- Verify multi-agent pipeline end-to-end with real brand runs
- Streamlit UI
- Multi-brand comparison
- Competitor benchmarking

---

Built by Neeraja Shah · 2026
