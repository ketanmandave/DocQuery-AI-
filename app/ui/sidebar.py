"""
Sidebar UI Component
====================
Handles:
- Workspace branding
- Document upload and ingestion
- Available knowledge base files and chunk metrics
- Privacy footer
"""

import os
import tempfile
import logging
import streamlit as st

logger = logging.getLogger(__name__)


def render_sidebar(rag_system, ingestion_pipeline):
    """Render the sidebar including file upload and document listing."""
    with st.sidebar:
        _render_brand()
        _render_uploader(ingestion_pipeline)
        _render_document_list(rag_system)
        _render_privacy_note()


def _render_brand():
    """Render workspace logo and title."""
    st.markdown("""
    <div class="brand-container">
        <div class="brand-icon">📄</div>
        <div>
            <div class="brand-title">DocuChat</div>
            <div class="brand-subtitle">Document workspace</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def _render_uploader(ingestion_pipeline):
    """Render file uploader and process uploaded PDF/TXT files."""
    st.markdown('<div class="section-label">Knowledge Base</div>', unsafe_allow_html=True)
    st.markdown("# Your Documents")

    uploaded_files = st.file_uploader(
        "Upload PDF or TXT files",
        type=["pdf", "txt", "text"],
        accept_multiple_files=True,
        label_visibility="collapsed",
        help="Drop PDF or TXT files here to add them to your knowledge base.",
    )

    if uploaded_files:
        if "processed_files" not in st.session_state:
            st.session_state.processed_files = set()

        for uploaded_file in uploaded_files:
            file_key = f"{uploaded_file.name}_{uploaded_file.size}"
            if file_key not in st.session_state.processed_files:
                with st.spinner(f"Processing {uploaded_file.name}..."):
                    _process_single_file(ingestion_pipeline, uploaded_file, file_key)


def _process_single_file(ingestion_pipeline, uploaded_file, file_key: str):
    """Save an uploaded file to a temporary location and ingest into vector store."""
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            tmp.write(uploaded_file.getbuffer())
            tmp_path = tmp.name

        result = ingestion_pipeline.ingest_file(tmp_path, uploaded_file.name)

        if result["status"] == "success":
            st.markdown(
                f'<div class="upload-success">'
                f'✅ <strong>{uploaded_file.name}</strong> — '
                f'{result["chunks"]} chunks from {result["pages"]} page(s) ingested'
                f'</div>',
                unsafe_allow_html=True,
            )
        elif result["status"] == "no_content":
            st.warning(f"⚠️ {uploaded_file.name} — No content could be extracted.")

        st.session_state.processed_files.add(file_key)

    except Exception as e:
        st.markdown(
            f'<div class="upload-error">'
            f'❌ Failed to process <strong>{uploaded_file.name}</strong>: {e}'
            f'</div>',
            unsafe_allow_html=True,
        )
        logger.exception("Upload error: %s", e)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)


def _render_document_list(rag_system):
    """Display the list of currently indexed documents and chunk count."""
    st.markdown("---")
    st.markdown('<div class="section-label">Available Files</div>', unsafe_allow_html=True)

    try:
        collection = rag_system.vector_store.collection
        total_chunks = collection.count()
        stored = collection.get(include=["metadatas"])
        sources = sorted({
            os.path.basename(meta.get("source", "Unknown").replace("\\", "/"))
            for meta in stored.get("metadatas", [])
            if meta
        })

        # Stats badge
        st.markdown(
            f'<div class="stats-badge">'
            f'<span class="stats-dot"></span>'
            f'{len(sources)} document{"s" if len(sources) != 1 else ""} · '
            f'{total_chunks} chunk{"s" if total_chunks != 1 else ""}'
            f'</div>',
            unsafe_allow_html=True,
        )

        if sources:
            for source in sources:
                ext = source.rsplit(".", 1)[-1].lower() if "." in source else ""
                icon = "📄" if ext == "pdf" else "📝"
                st.markdown(
                    f'<div class="doc-card">'
                    f'<span class="doc-icon">{icon}</span>'
                    f'<span class="doc-name">{source}</span>'
                    f'<div class="doc-meta">Indexed and ready</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.markdown(
                '<div class="empty-docs">'
                '<div class="empty-icon">＋</div>'
                '<div class="empty-title">No documents added yet</div>'
                '<div class="empty-hint">Upload a file to build your knowledge base.</div>'
                '</div>',
                unsafe_allow_html=True,
            )

    except Exception as e:
        st.error(f"Could not load document info: {e}")


def _render_privacy_note():
    """Render privacy assurance at the bottom of the sidebar."""
    st.markdown(
        '<div class="privacy-note">'
        '<span class="privacy-dot"></span>'
        'Answers use only your indexed documents'
        '</div>',
        unsafe_allow_html=True,
    )
