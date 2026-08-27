import os
import tempfile

from langchain_community.document_loaders.pdf import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.embeddings import EmbeddingManager
from app.vector_store import VectorStoreManager


class IngestionPipeline:
    """
    Handles file ingestion: load → split → embed → store in ChromaDB.
    Supports PDF and TXT files.
    """

    def __init__(
        self,
        embedding_manager: EmbeddingManager,
        vector_store: VectorStoreManager,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ):
        self.embedding_manager = embedding_manager
        self.vector_store = vector_store

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )

    # ------------------------------------------------------------------
    # Public
    # ------------------------------------------------------------------

    def ingest_file(self, file_path: str, original_filename: str) -> dict:
        """
        Ingest a single file (PDF or TXT) into the vector store.

        Returns a summary dict with counts.
        """

        ext = os.path.splitext(original_filename)[1].lower()

        if ext == ".pdf":
            documents = self._load_pdf(file_path, original_filename)
        elif ext in (".txt", ".text"):
            documents = self._load_txt(file_path, original_filename)
        else:
            raise ValueError(f"Unsupported file type: {ext}")

        # Split into chunks
        chunks = self.text_splitter.split_documents(documents)

        if not chunks:
            return {
                "filename": original_filename,
                "pages": len(documents),
                "chunks": 0,
                "status": "no_content",
            }

        # Generate embeddings
        texts = [chunk.page_content for chunk in chunks]
        embeddings = self.embedding_manager.generate_embedding(texts)

        # Store in ChromaDB
        self.vector_store.add_documents(chunks, embeddings)

        return {
            "filename": original_filename,
            "pages": len(documents),
            "chunks": len(chunks),
            "status": "success",
        }

    # ------------------------------------------------------------------
    # Private loaders
    # ------------------------------------------------------------------

    def _load_pdf(self, file_path: str, original_filename: str) -> list:
        """Load PDF using PyMuPDFLoader."""
        loader = PyMuPDFLoader(file_path)
        documents = loader.load()

        # The uploaded file is temporarily stored under a random system path.
        # Keep the user-facing filename in Chroma instead of that temp path.
        for document in documents:
            document.metadata["source"] = original_filename

        return documents

    def _load_txt(self, file_path: str, original_filename: str) -> list:
        """Load a plain text file as a single Document."""
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        return [
            Document(
                page_content=content,
                metadata={
                    "source": original_filename,
                    "file_path": file_path,
                    "page": 0,
                },
            )
        ]
