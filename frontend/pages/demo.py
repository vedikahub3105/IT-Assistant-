import os

import httpx
import streamlit as st


API_URL = os.getenv("ITASSIST_API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="ITAssist Demo", page_icon="IT", layout="wide")

try:
    response = httpx.post(
        f"{API_URL}/api/v1/auth/login",
        json={"email": "employee@itassist.local", "password": "employee123"},
        timeout=25,
    )
    if response.status_code == 200:
        data = response.json()
        st.session_state.token = data["access_token"]
        st.session_state.user = data["user"]
        st.switch_page("pages/dashboard.py")
    else:
        st.error("The demo environment is unavailable.")
        st.markdown('[Back to landing page](/landing)')
except httpx.RequestError:
    st.error("The ITAssist API is unavailable.")
    st.markdown('[Back to landing page](/landing)')
