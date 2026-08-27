"""
DocuChat — Streamlit RAG Document Assistant
============================================
Main application entry point.

Connects:
- Configuration and secrets management (app.config)
- Core RAG pipeline and ingestion services (app.rag, app.ingestion)
- Modular UI components (app.ui.styles, app.ui.sidebar, app.ui.chat)
"""

import streamlit as st

from app.config import sync_environment_variables
from app.ui.styles import apply_custom_styles
from app.ui.sidebar import render_sidebar
from app.ui.chat import render_chat_interface

# ── 1. Page Configuration ──────────────────────────────────────
st.set_page_config(
    page_title="DocuChat",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "DocuChat — RAG Document Assistant. Upload documents and get grounded answers.",
    },
)

# ── 2. Custom Styling ──────────────────────────────────────────
apply_custom_styles()


# ── 3. Cached RAG Service Initialization ───────────────────────
@st.cache_resource(show_spinner=False)
def load_services():
    """
    Initialize RAG and Ingestion services once and cache them.
    Keeps model loading out of Streamlit's rerun cycle.
    """
    sync_environment_variables()

    from app.rag import RAGSystem
    from app.ingestion import IngestionPipeline

    rag_system = RAGSystem()
    ingestion_pipeline = IngestionPipeline(
        embedding_manager=rag_system.embedding_manager,
        vector_store=rag_system.vector_store,
    )
    return rag_system, ingestion_pipeline


# ── 4. Session State Setup ─────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_welcome" not in st.session_state:
    st.session_state.show_welcome = True


# ── 5. Main Application Execution ──────────────────────────────
def main():
    rag_system, ingestion_pipeline = load_services()

    # Render Left Sidebar (Uploads, Document list, Status)
    render_sidebar(rag_system, ingestion_pipeline)

    # Render Main Chat Area (Welcome prompts, Messages, Input)
    render_chat_interface(rag_system)


if __name__ == "__main__":
    main()
