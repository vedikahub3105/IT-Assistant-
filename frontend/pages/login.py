import os

import httpx
import streamlit as st


API_URL = os.getenv("ITASSIST_API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Sign In | ITAssist",
    page_icon="IT",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
.stApp { background: #F7F9FD; }
.stApp > header, [data-testid="stSidebar"], [data-testid="stToolbar"] { display: none; }
.block-container { max-width: 520px !important; padding-top: 3.5rem !important; }
.auth-logo { display:flex; align-items:center; gap:10px; color:#101A2C; margin-bottom:28px; }
.auth-logo-mark { width:42px;height:42px;border-radius:10px;display:grid;place-items:center;color:white;background:linear-gradient(135deg,#4263EB,#5B8CFF);font-weight:800; }
.auth-logo strong { display:block;font-size:20px; }
.auth-logo span { display:block;color:#68758A;font-size:11px;text-transform:uppercase;letter-spacing:.7px;margin-top:3px; }
.auth-card { border:1px solid #E5E9F2;border-radius:12px;background:white;padding:34px 38px;box-shadow:0 18px 48px rgba(29,51,92,.08); }
.auth-card h1 { margin:0 0 8px;color:#101A2C;font-size:30px;letter-spacing:-1px; }
.auth-card .subtitle { color:#68758A;margin:0 0 24px;font-size:14px;line-height:1.6; }
.stTextInput input { min-height:46px;border-radius:7px;border-color:#DDE3EF !important; }
.stButton button { min-height:46px;border-radius:7px;font-weight:700; }
.auth-links { text-align:center;margin-top:18px;color:#68758A;font-size:13px; }
.auth-links a { color:#4263EB;font-weight:700;text-decoration:none; }
</style>
<div class="auth-logo">
  <span class="auth-logo-mark">✦</span>
  <span><strong>ITAssist</strong><span>AI HELPDESK PLATFORM</span></span>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="auth-card"><h1>Welcome back</h1><p class="subtitle">Sign in to your ITAssist workspace.</p></div>',
    unsafe_allow_html=True,
)

# Keep the form outside the presentation wrapper so Streamlit's native controls remain accessible.
email = st.text_input("Work email", placeholder="you@company.com")
password = st.text_input("Password", type="password")

col1, col2 = st.columns(2)
with col1:
    sign_in = st.button("Sign In", use_container_width=True, type="primary")
with col2:
    try_demo = st.button("Try Demo", use_container_width=True)

if try_demo:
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
            st.error("The demo account is unavailable. Please try again.")
    except httpx.RequestError:
        st.error("The ITAssist API is unavailable.")

if sign_in:
    if not email.strip() or not password:
        st.error("Enter both your email and password.")
    else:
        try:
            response = httpx.post(
                f"{API_URL}/api/v1/auth/login",
                json={"email": email.strip().lower(), "password": password},
                timeout=25,
            )
            if response.status_code == 200:
                data = response.json()
                st.session_state.token = data["access_token"]
                st.session_state.user = data["user"]
                st.switch_page("pages/dashboard.py")
            elif response.status_code in (401, 404):
                st.error("Incorrect email or password.")
            else:
                detail = response.json().get("detail", "Sign-in failed.")
                st.error(detail)
        except httpx.RequestError:
            st.error("The ITAssist API is unavailable.")

st.markdown(
    '<div class="auth-links">New to ITAssist? <a href="/signup" target="_top">Create an account</a><br>'
    '<a href="/landing" target="_top">← Back to website</a></div>',
    unsafe_allow_html=True,
)
