import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    try:
        import streamlit as st
        GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        GEMINI_API_KEY = None

if not GEMINI_API_KEY:
    raise ValueError(
        "Gemini API key not found! "
        "Please configure GEMINI_API_KEY in your .env file "
        "or Streamlit Cloud Secrets."
    )

GEMINI_MODEL = "gemini-3.5-flash-lite"