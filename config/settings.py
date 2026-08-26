import os
from dotenv import load_dotenv

load_dotenv()


def _get(key: str, default: str = "") -> str:
    """Read from streamlit secrets first, fall back to env vars."""
    try:
        import streamlit as st
        if hasattr(st, "secrets") and key in st.secrets:
            return st.secrets[key]
    except Exception:
        pass
    return os.getenv(key, default)


GOOGLE_API_KEY = _get("GOOGLE_API_KEY")
TAVILY_API_KEY = _get("TAVILY_API_KEY")
GEMINI_MODEL = _get("GEMINI_MODEL", "gemini-3.6-flash")
DATABASE_URL = _get("DATABASE_URL", "sqlite:///leads.db")
