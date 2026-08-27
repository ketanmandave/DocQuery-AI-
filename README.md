# 📄 DocuChat — Grounded RAG Document Assistant

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.45+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Enabled-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Store-FF6F61?style=for-the-badge&logo=databricks&logoColor=white)](https://www.trychroma.com/)
[![Groq](https://img.shields.io/badge/Groq-Fast%20Inference-F55036?style=for-the-badge&logo=fastapi&logoColor=white)](https://groq.com/)

**An end-to-end Retrieval-Augmented Generation (RAG) assistant that allows users to upload PDF or TXT documents and receive grounded, accurate answers backed by source citations and cosine similarity scores.**

</div>

---

## 🌟 Key Features

- 📑 **Multi-Format Ingestion**: Upload `.pdf`, `.txt`, and `.text` documents with real-time chunking and indexing feedback.
- 🧠 **Dense Semantic Embeddings**: Generates 384-dimensional dense vectors using `sentence-transformers/all-MiniLM-L6-v2`.
- 🗄️ **Persistent Vector Storage**: Built-in `ChromaDB` persistence to store embeddings, chunk text, and document metadata.
- 🔍 **Two-Stage Retrieval & Re-ranking**: Initial candidate retrieval from ChromaDB followed by exact Cosine Similarity re-ranking for maximum relevance.
- ⚡ **High-Speed AI Generation**: Leverages `ChatGroq` for sub-second, hallucination-resistant responses strictly grounded on your context.
- 📎 **Transparent Source Attribution**: Every response includes expandable citations displaying the source file name, page number, and similarity match percentage.
- 🎨 **Modern Modular UI**: Clean, light-theme interface built with Streamlit components, custom CSS tokens, starter prompt cards, and drag-and-drop support.
- ☁️ **Cloud-Ready**: 1-click deployment on Streamlit Community Cloud with decoupled secrets management.

---

## 🏗️ System Architecture & Workflow

```mermaid
flowchart TD
    subgraph Ingestion ["1. Document Ingestion Pipeline"]
        A[Upload PDF / TXT] --> B[PyMuPDF / Text Loader]
        B --> C[RecursiveCharacterTextSplitter<br/>chunk_size=500, overlap=100]
        C --> D[SentenceTransformer<br/>all-MiniLM-L6-v2]
        D --> E[(ChromaDB Persistent Store)]
    end

    subgraph QueryFlow ["2. Retrieval & Generation Pipeline"]
        F[User Question] --> G[Query Normalization & Embedding]
        G --> H[ChromaDB Semantic Candidate Query]
        E -. Candidate Chunks .-> H
        H --> I[Cosine Similarity Re-ranking]
        I --> J[Grounded Prompt Construction]
        J --> K[Groq LLM<br/>ChatGroq]
        K --> L[Answer + Source Citations & Match Scores]
    end

    style Ingestion fill:#f8f7ff,stroke:#7c3aed,stroke-width:2px
    style QueryFlow fill:#f0eeff,stroke:#6d28d9,stroke-width:2px
```

---

## 📂 Project Structure

The project adheres to a modular, production-ready architecture where every component has a single, well-defined responsibility:

```text
RAG/
├── streamlit_app.py        # 🚀 Main entry point (~65 lines application orchestrator)
├── app/
│   ├── __init__.py         # Package init & architecture documentation
│   ├── config.py           # ⚙️ Centralized environment variables & secrets loader
│   ├── embeddings.py       # 🧠 SentenceTransformers embedding generation
│   ├── vector_store.py     # 🗄️ ChromaDB persistent database manager
│   ├── retriever.py        # 🔍 Semantic search + cosine similarity re-ranking
│   ├── ingestion.py        # 📄 PDF/TXT loader and text chunking pipeline
│   ├── rag.py              # 🤖 End-to-end RAG orchestration with Groq LLM
│   └── ui/                 # 🎨 Clean UI Presentation Layer
│       ├── __init__.py
│       ├── styles.py       # Custom CSS design system & typography tokens
│       ├── sidebar.py      # Left sidebar (uploader, document list, stats)
│       └── chat.py         # Conversational interface, prompt cards & citations
├── data/
│   └── vectore_store/      # Persistent ChromaDB collection files
├── .streamlit/
│   ├── config.toml         # Theme settings (Light theme & upload limits)
│   └── secrets.toml.example# Secrets template for Streamlit Cloud
├── .env.example            # Local environment template (No secrets committed)
├── requirements.txt        # Python dependencies
└── README.md               # Documentation
```

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the Repository

```bash
git clone https://github.com/ketanmandave/DocQuery-AI-.git
cd DocQuery-AI-
```

### 2. Create and Activate a Virtual Environment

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

### 4. Configure Environment Variables

Create your `.env` file from the provided template:

```bash
cp .env.example .env
```

Add your **Groq API Key** in `.env`:
```env
GROQ_API_KEY=gsk_your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
VECTOR_DB_PATH=data/vectore_store
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

> 🔒 *Note: Never commit your `.env` file or API keys to GitHub. It is protected by `.gitignore`.*

### 5. Launch the Application

```bash
streamlit run streamlit_app.py
```

The app will launch in your browser at: **`http://localhost:8501`**

---

## ☁️ Deploying to Streamlit Community Cloud (Free)

1. **Push your code to GitHub**:
   ```bash
   git add .
   git commit -m "Deploy DocuChat RAG application"
   git push origin main
   ```

2. **Sign in to Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io/) and log in with GitHub.

3. **Create a New App**:
   - Click **New app** ➔ Select your repository (`DocQuery-AI-`) and branch (`main`).
   - Set **Main file path** to: `streamlit_app.py`.

4. **Add Secrets**:
   - In **Advanced Settings ➔ Secrets**, paste:
     ```toml
     GROQ_API_KEY = "your-groq-api-key-here"
     ```

5. **Deploy!**
   - Click **Deploy**. Streamlit Cloud will install dependencies, load the cached models, and publish your live app URL!

---

## 💡 How to Use

1. **Upload Documents**: Drag & drop your PDF or TXT files onto the sidebar uploader.
2. **Indexing**: The pipeline automatically extracts text, creates chunks, and generates vector embeddings.
3. **Ask Questions**: Type any query into the chat input or click one of the quick starter prompt cards.
4. **Inspect Sources**: Expand the **📎 Sources** dropdown beneath any answer to verify the exact document pages and similarity confidence score.

---

## 🛠️ Technology Stack

| Layer | Component | Technology |
| :--- | :--- | :--- |
| **Application & UI** | Frontend Framework | [Streamlit](https://streamlit.io/) (v1.45+) |
| **LLM Inference** | Language Model | [Groq Cloud](https://groq.com/) (`ChatGroq`) |
| **Embeddings** | Dense Vector Representation | [SentenceTransformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`) |
| **Vector DB** | Persistent Storage | [ChromaDB](https://www.trychroma.com/) |
| **Document Processing** | PDF Parsing & Splitting | [PyMuPDF](https://pymupdf.readthedocs.io/) & [LangChain Text Splitters](https://python.langchain.com/) |

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
