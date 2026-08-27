"""
RAG Application Package
=======================
Core architecture for DocuChat:

Backend Engine:
- config: Centralized environment variables & secrets loader
- embeddings: SentenceTransformers embedding generator (all-MiniLM-L6-v2)
- vector_store: ChromaDB persistent vector database manager
- retriever: Semantic retriever with cosine-similarity re-ranking
- ingestion: PDF/TXT loader and recursive chunking pipeline
- rag: Complete RAG pipeline orchestration with Groq LLM

Frontend UI:
- ui.styles: CSS design system, typography, and light-theme overrides
- ui.sidebar: File uploader, status indicators, and indexed document browser
- ui.chat: Conversational history, prompt templates, and source citations
"""
