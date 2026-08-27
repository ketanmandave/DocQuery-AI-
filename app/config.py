"""
Configuration and Environment Settings
======================================
Handles loading environment variables and Streamlit secrets.
"""

import os
import streamlit as st
from dotenv import load_dotenv

# Load local .env file if present
load_dotenv()


def get_secret(key: str, default: str = "") -> str:
    """
    Read setting from Streamlit secrets (for cloud deployment)
    with a fallback to environment variables (for local development).
    """
    try:
        return st.secrets[key]
    except (KeyError, FileNotFoundError):
        return os.getenv(key, default)


def sync_environment_variables():
    """
    Sync Streamlit secrets to os.environ so backend modules (Groq, Chroma, etc.)
    can read them without needing streamlit dependencies.
    """
    groq_key = get_secret("GROQ_API_KEY")
    if groq_key:
        os.environ["GROQ_API_KEY"] = groq_key

    for key in (
        "GROQ_MODEL",
        "EMBEDDING_MODEL",
        "VECTOR_DB_PATH",
        "VECTOR_DB_SEED_PATH",
        "MODEL_CACHE_DIR",
    ):
        val = get_secret(key)
        if val:
            os.environ[key] = val
