import os

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


def get_api_url() -> str:
    try:
        api_url = st.secrets.get("ITASSIST_API_URL")
    except StreamlitSecretNotFoundError:
        api_url = None

    if api_url:
        return str(api_url).rstrip("/")

    return os.getenv("ITASSIST_API_URL", "http://127.0.0.1:8000").rstrip("/")
