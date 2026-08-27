"""
Chat UI Component
=================
Handles:
- Main conversation header
- Welcome screen and quick-start suggestion prompts
- Chat message history rendering
- Source citation expanders (relevance match, file name, page numbers)
- Chat input interaction with RAG system
"""

import logging
import streamlit as st

logger = logging.getLogger(__name__)

# Predefined prompt suggestions for new users
SUGGESTED_PROMPTS = [
    ("01", "Summarize the key points", "Summarize the key points from my documents"),
    ("02", "Show the topics covered", "What topics are covered in my documents?"),
    ("03", "Explain the main concepts", "Explain the main concepts in simple language"),
]


def render_chat_interface(rag_system):
    """Render the main chat window, history, and input prompt."""
    _render_header()

    # If no messages yet, show the welcome screen with quick-start tips
    if st.session_state.show_welcome and not st.session_state.messages:
        _render_welcome_screen()

    # Handle any queued prompt from quick-start tip clicks
    _handle_queued_tip(rag_system)

    # Render ongoing chat history
    _render_messages()

    # Handle user input via chat bar
    _handle_chat_input(rag_system)


def _render_header():
    """Render the top title section."""
    st.markdown("""
    <div class="chat-header">
        <div class="chat-header-eyebrow">Grounded assistant</div>
        <h1 class="chat-header-title">Ask your documents</h1>
    </div>
    """, unsafe_allow_html=True)


def _render_welcome_screen():
    """Render introduction banner and clickable starter buttons."""
    st.markdown("""
    <div class="welcome-card">
        <div class="welcome-spark">✦ Search across your knowledge base</div>
        <div class="welcome-heading">
            Find answers without digging<br/>through every page.
        </div>
        <div class="welcome-desc">
            Upload your files, then ask a clear question.
            Each response includes the document pages used to answer.
        </div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(len(SUGGESTED_PROMPTS))
    for idx, (num, label, full_query) in enumerate(SUGGESTED_PROMPTS):
        with cols[idx]:
            if st.button(f"**{num}** {label}", key=f"tip_{num}", use_container_width=True):
                st.session_state.show_welcome = False
                st.session_state.tip_question = full_query
                st.rerun()


def _handle_queued_tip(rag_system):
    """Execute a prompt that was triggered by clicking a quick-start card."""
    if "tip_question" in st.session_state:
        question = st.session_state.pop("tip_question")
        st.session_state.messages.append({"role": "user", "content": question})
        st.session_state.show_welcome = False

        answer, sources = _get_ai_response(rag_system, question)
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources,
        })
        st.rerun()


def _render_messages():
    """Display the conversation history with source citation expanders."""
    for msg in st.session_state.messages:
        avatar = "📄" if msg["role"] == "assistant" else "👤"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

            sources = msg.get("sources", [])
            if sources:
                _render_sources_expander(sources)


def _render_sources_expander(sources: list):
    """Render an expandable panel showing document sources and match scores."""
    count = len(sources)
    with st.expander(f"📎 {count} source{'s' if count > 1 else ''} found", expanded=False):
        for s in sources:
            metadata = s.get("metadata", {})
            file_name = metadata.get("source") or metadata.get("file_path") or "Unknown"
            page = metadata.get("page")
            page_str = f" · Page {page + 1}" if page is not None else ""
            score = s.get("similarity_score", 0) * 100

            st.markdown(
                f'<div class="source-card">'
                f'<div class="source-header">'
                f'<span class="source-rank">#{s.get("rank", "?")}</span>'
                f'<span class="source-score">{score:.1f}% match</span>'
                f'</div>'
                f'<div class="source-file">{file_name}{page_str}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


def _handle_chat_input(rag_system):
    """Handle new prompt submissions from the bottom chat input box."""
    if prompt := st.chat_input("Ask something about your documents…"):
        st.session_state.show_welcome = False
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="📄"):
            with st.spinner("Thinking..."):
                answer, sources = _get_ai_response(rag_system, prompt)

            st.markdown(answer)
            if sources:
                _render_sources_expander(sources)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources,
        })


def _get_ai_response(rag_system, question: str) -> tuple[str, list]:
    """Invoke RAG system to retrieve context and generate an answer."""
    try:
        if rag_system.llm is None:
            return (
                "⚠️ **GROQ_API_KEY** is not configured. "
                "Please configure your Groq API key in Streamlit secrets or your `.env` file.",
                [],
            )
        result = rag_system.ask(question)
        answer = result.get("answer", "No answer was returned.")
        sources = result.get("sources", [])
        return answer, sources
    except Exception as e:
        logger.exception("Chat query error: %s", e)
        return f"Sorry, something went wrong while generating the answer.\n\n`{e}`", []
