"""
Custom CSS & Styling System
===========================
Defines the visual design system: fonts, gradients, badges,
document cards, and modern light-theme component styling.
"""

import streamlit as st

CUSTOM_CSS = """
<style>
/* ── Google Font ────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* { 
    font-family: 'Inter', sans-serif; 
}

/* ── Hide Streamlit Defaults ────────────────────────────── */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

/* ── Global Background ──────────────────────────────────── */
.stApp {
    background: linear-gradient(145deg, #ffffff 0%, #f8f7ff 50%, #f3f1ff 100%);
}

/* ── Sidebar Styling ────────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f7ff 0%, #f0eeff 100%);
    border-right: 1px solid #e9e5f5;
}
section[data-testid="stSidebar"] .stMarkdown h1 {
    background: linear-gradient(135deg, #7c3aed 0%, #8b5cf6 50%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    margin-bottom: 0.25rem;
}

/* ── Brand Logo ─────────────────────────────────────────── */
.brand-container {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 0 16px 0;
}
.brand-icon {
    width: 40px; height: 40px;
    background: linear-gradient(135deg, #7c3aed, #6d28d9);
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px;
    box-shadow: 0 4px 12px rgba(124, 58, 237, 0.2);
}
.brand-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #1e1b4b;
}
.brand-subtitle {
    color: #6b7280;
    font-size: 0.8rem;
    font-weight: 400;
    letter-spacing: 0.03em;
}

/* ── Section Labels ─────────────────────────────────────── */
.section-label {
    color: #7c3aed;
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-bottom: 6px;
}

/* ── Document Cards ─────────────────────────────────────── */
.doc-card {
    background: #ffffff;
    border: 1px solid #e9e5f5;
    border-radius: 10px;
    padding: 12px 14px;
    margin-bottom: 8px;
    transition: all 0.2s ease;
    box-shadow: 0 1px 3px rgba(124, 58, 237, 0.04);
}
.doc-card:hover {
    background: #faf8ff;
    border-color: #c4b5fd;
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(124, 58, 237, 0.08);
}
.doc-name {
    color: #1e1b4b;
    font-weight: 500;
    font-size: 0.88rem;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.doc-meta {
    color: #6b7280;
    font-size: 0.75rem;
    margin-top: 3px;
}
.doc-icon {
    font-size: 1.1rem;
    margin-right: 8px;
}

/* ── Stats Badge ────────────────────────────────────────── */
.stats-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #f3f0ff;
    border: 1px solid #ddd6fe;
    border-radius: 20px;
    padding: 5px 14px;
    color: #7c3aed;
    font-size: 0.78rem;
    font-weight: 500;
    margin-bottom: 12px;
}
.stats-dot {
    width: 6px; height: 6px;
    background: #22c55e;
    border-radius: 50%;
    display: inline-block;
}

/* ── Privacy Note ───────────────────────────────────────── */
.privacy-note {
    display: flex;
    align-items: center;
    gap: 8px;
    color: #6b7280;
    font-size: 0.72rem;
    padding: 12px 0;
    border-top: 1px solid #e9e5f5;
    margin-top: 16px;
}
.privacy-dot {
    width: 5px; height: 5px;
    background: #22c55e;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

/* ── Chat Header ────────────────────────────────────────── */
.chat-header {
    padding: 16px 0 20px 0;
    border-bottom: 1px solid #e9e5f5;
    margin-bottom: 20px;
}
.chat-header-eyebrow {
    color: #7c3aed;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 4px;
}
.chat-header-title {
    color: #1e1b4b;
    font-size: 1.5rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    margin: 0;
}

/* ── Welcome Card ───────────────────────────────────────── */
.welcome-card {
    background: linear-gradient(145deg, #f8f5ff 0%, #f0eeff 100%);
    border: 1px solid #e0d9f7;
    border-radius: 16px;
    padding: 32px;
    margin: 20px 0;
    text-align: center;
    box-shadow: 0 2px 12px rgba(124, 58, 237, 0.06);
}
.welcome-spark {
    color: #7c3aed;
    font-size: 1rem;
}
.welcome-heading {
    color: #1e1b4b;
    font-size: 1.35rem;
    font-weight: 600;
    line-height: 1.4;
    margin: 12px 0;
}
.welcome-desc {
    color: #6b7280;
    font-size: 0.9rem;
    line-height: 1.6;
    max-width: 500px;
    margin: 0 auto;
}

/* ── Source Cards ────────────────────────────────────────── */
.source-card {
    background: #f8f5ff;
    border: 1px solid #e0d9f7;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 6px 0;
}
.source-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 4px;
}
.source-rank {
    color: #7c3aed;
    font-size: 0.75rem;
    font-weight: 700;
}
.source-score {
    background: #ede9fe;
    color: #6d28d9;
    font-size: 0.7rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 10px;
}
.source-file {
    color: #6b7280;
    font-size: 0.78rem;
}

/* ── Status Alerts ──────────────────────────────────────── */
.upload-success {
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    border-radius: 10px;
    padding: 12px 16px;
    color: #166534;
    font-size: 0.85rem;
    margin-bottom: 8px;
}
.upload-error {
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-radius: 10px;
    padding: 12px 16px;
    color: #991b1b;
    font-size: 0.85rem;
    margin-bottom: 8px;
}

/* ── Empty State ────────────────────────────────────────── */
.empty-docs {
    text-align: center;
    padding: 24px 12px;
    color: #9ca3af;
}
.empty-icon {
    font-size: 2rem;
    margin-bottom: 8px;
    opacity: 0.5;
}
.empty-title {
    color: #6b7280;
    font-size: 0.85rem;
    font-weight: 500;
}
.empty-hint {
    color: #9ca3af;
    font-size: 0.75rem;
    margin-top: 4px;
}

/* ── Streamlit UI Overrides ─────────────────────────────── */
.stChatMessage {
    border-radius: 12px !important;
    margin-bottom: 8px !important;
}

.stChatInput > div {
    border-color: #e0d9f7 !important;
    border-radius: 12px !important;
    background: #ffffff !important;
}
.stChatInput > div:focus-within {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 2px rgba(124, 58, 237, 0.1) !important;
}

section[data-testid="stSidebar"] .stFileUploader > div {
    border-color: #e0d9f7 !important;
    border-radius: 12px !important;
    background: #ffffff !important;
}
section[data-testid="stSidebar"] .stFileUploader > div:hover {
    border-color: #c4b5fd !important;
    background: #faf8ff !important;
}
</style>
"""


def apply_custom_styles():
    """Inject custom CSS into the Streamlit app."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
