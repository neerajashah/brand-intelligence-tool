# Brand Intelligence Tool

An AI-powered brand analysis tool using RAG (Retrieval-Augmented Generation) with LangChain, FAISS, and Gemini 2.5 Flash.

## What it does

Upload a brand document (PDF) and receive structured AI-generated brand analysis across seven dimensions:
- Keller CBBE score and verdict
- Kapferer Brand Identity Prism mapping
- UVP clarity and test results
- Brand Voice score
- Emotional resonance analysis
- Content recommendations (Instagram, bio, menu copy)
- Reality gap analysis

## Status

🚧 Work in progress — currently single-PDF input via Google Colab. Streamlit UI and multi-brand comparison coming soon.

## Stack

- LangChain + LangChain-Google-GenAI
- Gemini 2.5 Flash (LLM) + Gemini Embedding 001 (embeddings)
- FAISS vector store
- PyPDFLoader

## How to run

1. Open `BrandAI.ipynb` in Google Colab
2. Mount your Google Drive
3. Add your Gemini API key from [aistudio.google.com](https://aistudio.google.com)
4. Place your brand PDF in Google Drive and update the path in Cell 3
5. Run all cells

Built by [Neeraja Shah](https://github.com/neerajashah) · 2026