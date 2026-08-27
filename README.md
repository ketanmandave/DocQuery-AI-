# DocuChat — RAG Document Assistant

DocuChat is a Retrieval-Augmented Generation (RAG) application built with **Streamlit** that lets users upload PDF or text documents and ask questions grounded in their content. It combines semantic search, persistent vector storage, and a Groq-hosted language model through a conversational chat interface.

## Features

- Upload PDF, TXT, and TEXT documents through drag-and-drop or file browser
- Extract and split document text into overlapping chunks
- Generate semantic embeddings with `all-MiniLM-L6-v2`
- Store and search embeddings using persistent ChromaDB storage
- Re-rank retrieved chunks using cosine similarity
- Generate document-grounded answers with Groq LLM
- Display source pages and similarity scores for each answer
- Treat equivalent questions consistently regardless of capitalization
- Premium dark-themed UI with responsive layout
- One-click deployment to Streamlit Community Cloud

## How It Works

```mermaid
flowchart LR
    A[Upload PDF or TXT] --> B[Extract and split text]
    B --> C[SentenceTransformer embeddings]
    C --> D[(ChromaDB)]
    E[User question] --> F[Semantic retrieval]
    D --> F
    F --> G[Cosine re-ranking]
    G --> H[Groq language model]
    H --> I[Grounded answer and sources]
```

The application normalizes each question before embedding it. ChromaDB returns a wider candidate set, and the retriever calculates cosine similarity again before selecting the strongest context for the language model.

## Technology Stack

| Area               | Technologies                             |
| ------------------ | ---------------------------------------- |
| Frontend & Backend | Python, Streamlit                        |
| RAG Orchestration  | LangChain                                |
| Embeddings         | SentenceTransformers, `all-MiniLM-L6-v2` |
| Vector Database    | ChromaDB                                 |
| Language Model     | Groq API                                 |
| Document Parsing   | PyMuPDF                                  |

## Project Structure

```text
RAG/
├── streamlit_app.py        # Streamlit entry point (~50 lines orchestrator)
├── app/
│   ├── __init__.py         # Package init & architecture documentation
│   ├── config.py           # Centralized environment & secrets loader
│   ├── embeddings.py       # SentenceTransformer embedding generation
│   ├── vector_store.py     # Persistent ChromaDB management
│   ├── retriever.py        # Semantic retrieval and cosine re-ranking
│   ├── ingestion.py        # PDF/TXT loader and chunking pipeline
│   ├── rag.py              # End-to-end RAG orchestration with Groq LLM
│   └── ui/                 # Modular UI presentation layer
│       ├── __init__.py
│       ├── styles.py       # Visual design system & custom CSS
│       ├── sidebar.py      # Sidebar, document upload & library stats
│       └── chat.py         # Conversational interface & source citations
├── data/
│   └── vectore_store/      # Persistent ChromaDB collection
├── .streamlit/
│   ├── config.toml         # Streamlit theme & server configuration
│   └── secrets.toml.example# Secrets template for Streamlit Cloud
├── .env.example            # Environment variable template
├── requirements.txt        # Python dependencies
└── Pipeline.ipynb          # RAG experimentation notebook
```

## Local Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd RAG
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv ragvenv
.\ragvenv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv ragvenv
source ragvenv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The first run may take longer while SentenceTransformers downloads the embedding model.

### 4. Configure Environment Variables

Copy `.env.example` to `.env` and add your Groq API key:

```bash
cp .env.example .env
```

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
VECTOR_DB_PATH=data/vectore_store
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

> **Do not** commit the `.env` file or expose your API key.

### 5. Run the Application

```bash
streamlit run streamlit_app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

## Deploy to Streamlit Cloud

1. **Push to GitHub** — commit and push all changes to your repository.
2. **Go to** [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. **Create a new app** — select your repo, branch, and set `streamlit_app.py` as the main file.
4. **Add secrets** — in app **Settings → Secrets**, add:
   ```toml
   GROQ_API_KEY = "your-groq-api-key-here"
   ```
5. **Deploy** — Streamlit Cloud installs dependencies and launches your app.

> **Note:** The bundled vector store (`data/vectore_store/`) is included in the repo, so pre-indexed documents are available on deployment. Documents uploaded at runtime will be lost on app restart (Streamlit Cloud uses ephemeral storage).

## Usage

1. Upload a PDF or text document from the sidebar.
2. Wait for the document to be processed and indexed.
3. Ask a specific question about the uploaded content.
4. Review the generated answer and its source citations.

**Example questions:**

```text
What is object-oriented programming?
Explain the main concepts in simple language.
Summarize the important topics in this document.
```

## Current Limitations

- PDF extraction works with text-based PDFs; scanned documents require OCR.
- The default upload limit is 15 MB per file.
- Answer generation requires a valid Groq API key and internet connection.
- Large embedding models can require significant memory during startup.
- Documents uploaded at runtime are lost when Streamlit Cloud restarts the app.

## Future Improvements

- Add OCR support for scanned documents
- Prevent duplicate document ingestion
- Add document deletion and collection management
- Stream generated answers in real time
- Add automated tests
- Support additional document formats (DOCX, CSV)

## License

This project is provided for learning and portfolio purposes. Add a license file before allowing reuse or redistribution.
