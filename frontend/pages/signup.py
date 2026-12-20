import os

import httpx
import streamlit as st


API_URL = os.getenv("ITASSIST_API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Create Account | ITAssist",
    page_icon="IT",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
.stApp { background: #F7F9FD; }
.stApp > header, [data-testid="stSidebar"], [data-testid="stToolbar"] { display:none; }
.block-container { max-width:520px !important;padding-top:3rem !important; }
.auth-logo { display:flex;align-items:center;gap:10px;color:#101A2C;margin-bottom:22px; }
.auth-logo-mark { width:42px;height:42px;border-radius:10px;display:grid;place-items:center;color:white;background:linear-gradient(135deg,#4263EB,#5B8CFF);font-weight:800; }
.auth-logo strong { display:block;font-size:20px; }
.auth-logo span { display:block;color:#68758A;font-size:11px;text-transform:uppercase;letter-spacing:.7px;margin-top:3px; }
.auth-card { border:1px solid #E5E9F2;border-radius:12px;background:white;padding:30px 38px 20px;box-shadow:0 18px 48px rgba(29,51,92,.08); }
.auth-card h1 { margin:0 0 7px;color:#101A2C;font-size:30px;letter-spacing:-1px; }
.auth-card .subtitle { color:#68758A;margin:0 0 22px;font-size:14px;line-height:1.6; }
.stTextInput input { min-height:46px;border-radius:7px;border-color:#DDE3EF !important; }
.stButton button { min-height:46px;border-radius:7px;font-weight:700; }
.auth-links { text-align:center;margin-top:18px;color:#68758A;font-size:13px; }
.auth-links a { color:#4263EB;font-weight:700;text-decoration:none; }
</style>
<div class="auth-logo">
  <span class="auth-logo-mark">✦</span>
  <span><strong>ITAssist</strong><span>AI HELPDESK PLATFORM</span></span>
</div>
<div class="auth-card">
  <h1>Create your account</h1>
  <p class="subtitle">Use ITAssist to get help and manage support requests.</p>
</div>
""",
    unsafe_allow_html=True,
)

name = st.text_input("Full name", placeholder="Alex Employee")
email = st.text_input("Work email", placeholder="you@company.com")
password = st.text_input("Password", type="password", placeholder="Minimum 8 characters")
confirm = st.text_input("Confirm password", type="password")

create_account = st.button("Create Account", use_container_width=True, type="primary")

if create_account:
    if len(name.strip()) < 2:
        st.error("Enter your full name.")
    elif "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        st.error("Enter a valid email address.")
    elif len(password) < 8:
        st.error("Password must contain at least 8 characters.")
    elif password != confirm:
        st.error("Passwords do not match.")
    else:
        try:
            response = httpx.post(
                f"{API_URL}/api/v1/auth/signup",
                json={"name": name.strip(), "email": email.strip().lower(), "password": password},
                timeout=25,
            )
            if response.status_code in (200, 201):
                data = response.json()
                st.session_state.token = data["access_token"]
                st.session_state.user = data["user"]
                st.success("Account created successfully.")
                st.switch_page("pages/dashboard.py")
            elif response.status_code == 409:
                st.error("An account with this email already exists.")
            else:
                try:
                    detail = response.json().get("detail", "Account creation failed.")
                except ValueError:
                    detail = "Account creation failed."
                st.error(detail if isinstance(detail, str) else str(detail))
        except httpx.RequestError:
            st.error("The ITAssist API is unavailable.")

st.markdown(
    '<div class="auth-links">Already have an account? <a href="/login" target="_top">Sign in</a><br>'
    '<a href="/landing" target="_top">← Back to website</a></div>',
    unsafe_allow_html=True,
)
