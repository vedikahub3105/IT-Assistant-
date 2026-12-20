import os
import re

import httpx
import streamlit as st

API_URL = os.getenv("ITASSIST_API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="ITAssist workspace", page_icon="IT", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.block-container {max-width: 980px; padding-top: 1.6rem; padding-bottom: 4.5rem;}
.stAppHeader, [data-testid="stToolbar"] {display: none !important;}
section[data-testid="stSidebar"] {border-right: 1px solid #253651;}
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {line-height: 1.55;}
[data-testid="stChatMessage"] {
  border: 0;
  background: transparent;
  padding: .35rem 0;
  box-shadow: none;
}
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
  border: 1px solid #E5E9F2;
  border-radius: 14px;
  background: #FFFFFF;
  padding: .9rem 1.05rem;
  box-shadow: 0 5px 16px rgba(16, 26, 44, .035);
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stMarkdownContainer"] {
  background: #EEF2FF;
  border-color: #DCE4FF;
}
.stButton button, [data-testid="stFormSubmitButton"] button {
  border-radius: 8px;
  min-height: 42px;
  font-weight: 650;
  transition: transform .16s ease, box-shadow .16s ease;
}
.stButton button:hover, [data-testid="stFormSubmitButton"] button:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(66, 99, 235, .14);
}
[data-testid="stMetric"] {
  border: 1px solid #E5E9F2;
  border-radius: 12px;
  padding: 1rem 1.15rem;
  background: #FFFFFF;
}
[data-testid="stChatInput"] {
  border-color: #DCE3F0;
  border-radius: 14px;
  box-shadow: 0 10px 30px rgba(16, 26, 44, .10);
}
.workspace-kicker {
  color: #4263EB;
  font-size: .75rem;
  font-weight: 750;
  letter-spacing: .09em;
  text-transform: uppercase;
}
.welcome-panel {
  border: 1px solid #E5E9F2;
  border-radius: 16px;
  padding: 1.5rem;
  background: linear-gradient(135deg, #FFFFFF 0%, #F3F6FF 100%);
}
@media (prefers-reduced-motion: reduce) {
  .stButton button, [data-testid="stFormSubmitButton"] button {transition: none;}
}
</style>
""", unsafe_allow_html=True)


def stream_answer(answer: str):
    for part in re.split(r"(\s+)", answer):
        if part:
            yield part


def api(method: str, path: str, **kwargs):
    headers = kwargs.pop("headers", {})
    token = st.session_state.get("token")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        response = httpx.request(method, f"{API_URL}{path}", headers=headers, timeout=25, **kwargs)
        if response.status_code >= 400:
            detail = response.json().get("detail", "Request failed")
            st.error(detail if isinstance(detail, str) else str(detail))
            return None
        return response.json()
    except httpx.RequestError:
        st.error("The ITAssist API is unavailable. Start the backend and try again.")
        return None


if "token" not in st.session_state:
    st.session_state.token = None
    st.session_state.user = None


if not st.session_state.token:
    st.switch_page("pages/login.py")

user = st.session_state.user
with st.sidebar:
    st.markdown("## ✦ ITAssist")
    st.caption("AI Helpdesk Platform")
    st.divider()
    st.caption(f"{user['name']}\n{user['role']}")
    role = user["role"]
    if role == "Employee":
        page = st.radio("Workspace", ["Chat", "My Tickets"], label_visibility="collapsed", captions=["Ask ITAssist for help", "Track your requests"])
    elif role == "Agent":
        page = st.radio("Workspace", ["Ticket Queue", "My Tickets"], label_visibility="collapsed", captions=["Review incoming requests", "Track assigned work"])
    else:
        page = st.radio("Workspace", ["Dashboard", "Users"], label_visibility="collapsed", captions=["Application overview", "Manage accounts"])
    st.divider()
    if role == "Employee" and page == "Chat":
        st.markdown("#### Recent chats")
        if st.button("New conversation", icon=":material/edit_square:", width="stretch", type="primary"):
            data = api("POST", "/api/v1/chat/conversations", params={"title": "New IT conversation"})
            if data:
                st.session_state.conversation_id = data["conversation_id"]
                st.session_state.messages = []
                st.rerun()

        conversations = api("GET", "/api/v1/chat/conversations") or []
        for conversation in conversations:
            label = conversation["title"][:34] + ("..." if len(conversation["title"]) > 34 else "")
            if st.button(
                label,
                key=f"sidebar-{conversation['conversation_id']}",
                width="stretch",
                type="tertiary",
                help=conversation["title"],
            ):
                detail = api("GET", f"/api/v1/chat/conversations/{conversation['conversation_id']}")
                if detail:
                    st.session_state.conversation_id = detail["conversation_id"]
                    st.session_state.messages = detail["messages"]
                    st.rerun()
        st.divider()

    if st.button("Sign out", icon=":material/logout:", width="stretch"):
        st.session_state.token = None
        st.session_state.user = None
        st.rerun()


if page == "Chat":
    first_name = user["name"].split()[0]
    st.markdown('<div class="workspace-kicker">PERSONAL IT SUPPORT</div>', unsafe_allow_html=True)
    st.title(f"Hi {first_name}, how can I help?")
    st.caption("Describe the issue in your own words. ITAssist will guide you through the next steps.")

    if "conversation_id" not in st.session_state:
        data = api("POST", "/api/v1/chat/conversations", params={"title": "New IT conversation"})
        if data:
            st.session_state.conversation_id = data["conversation_id"]
            st.session_state.messages = []

    if st.session_state.get("messages"):
        for message in st.session_state.messages:
            is_assistant = message["sender"] == "Assistant"
            with st.chat_message(
                "assistant" if is_assistant else "user",
                avatar=":material/support_agent:" if is_assistant else ":material/person:",
            ):
                st.markdown(message["content"])
    else:
        st.markdown(
            '<div class="welcome-panel"><div class="workspace-kicker">YOUR AI IT ASSISTANT</div>'
            '<h3>What would you like help with?</h3>'
            '<p style="color:#68758A;margin-bottom:0">Start with a short description of the issue. You can add the exact error, device, or what you already tried.</p></div>',
            unsafe_allow_html=True,
        )
        st.write("")
        topics = st.columns(3)
        prompts = [
            (":material/lock:", "My email sign-in or MFA is not working"),
            (":material/vpn_lock:", "VPN cannot connect from my remote location"),
            (":material/security:", "I received a suspicious email"),
        ]
        for topic, (icon, prompt_text) in zip(topics, prompts):
            if topic.button(prompt_text, icon=icon, width="stretch", type="secondary"):
                st.session_state.pending_prompt = prompt_text

    prompt = None
    if "pending_prompt" in st.session_state:
        prompt = st.session_state.pop("pending_prompt")

    with st.bottom:
        typed_prompt = st.chat_input(
            "Message ITAssist...",
            submit_mode="disable",
            key="itassist_chat_input",
        )
        if typed_prompt:
            prompt = typed_prompt

    if prompt:
        with st.chat_message("user", avatar=":material/person:"):
            st.markdown(prompt)
        with st.chat_message("assistant", avatar=":material/support_agent:"):
            with st.spinner("ITAssist is thinking..."):
                data = api(
                    "POST",
                    "/api/v1/chat/messages",
                    json={
                        "conversation_id": st.session_state.conversation_id,
                        "message": prompt,
                    },
                )
            if data:
                answer = st.write_stream(stream_answer(data["answer"]), cursor=":primary[▍]")
        if data:
            st.session_state.messages.append({"sender": "Employee", "content": prompt})
            st.session_state.messages.append({"sender": "Assistant", "content": answer})

    if st.session_state.get("messages"):
        c1, c2 = st.columns(2)
        if c1.button("Mark as resolved", icon=":material/check_circle:", width="stretch"):
            data = api("PATCH", f"/api/v1/chat/conversations/{st.session_state.conversation_id}/resolve")
            if data:
                st.success("Marked as resolved.")
        if c2.button("Request human support", icon=":material/support_agent:", width="stretch"):
            st.session_state.show_ticket_form = True

    if st.session_state.get("show_ticket_form"):
        with st.form("ticket_form"):
            st.markdown("#### Create a support request")
            st.caption("Add the details that will help the IT team investigate.")
            title = st.text_input("Issue summary")
            description = st.text_area("What happened?", placeholder="Include the exact error or unexpected behavior.")
            category = st.selectbox(
                "Category",
                [
                    "Network / Wi-Fi",
                    "VPN / Remote Access",
                    "Login / MFA",
                    "Email",
                    "Software / Business App",
                    "Meeting / Collaboration",
                    "Printer / Hardware",
                    "Security / Suspicious Message",
                    "Onboarding / Access Request",
                    "Other",
                ],
            )
            impact = st.selectbox(
                "Who is affected?",
                ["Only me", "A team or department", "Multiple locations", "Organization-wide", "Not sure"],
            )
            tried = st.text_area(
                "Troubleshooting already tried",
                placeholder="For example: restarted the device, reconnected to Wi-Fi, or checked another device.",
            )
            priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
            if st.form_submit_button("Create support ticket", icon=":material/send:", width="stretch"):
                if len(title.strip()) < 3 or len(description.strip()) < 3:
                    st.error("Add a short issue summary and a description.")
                else:
                    ticket_description = (
                        f"{description.strip()}\n\n"
                        f"Impact: {impact}\n"
                        f"Troubleshooting already tried:\n{tried.strip() or 'Not provided'}"
                    )
                    ticket = api(
                        "POST",
                        "/api/v1/tickets",
                        json={
                            "conversation_id": st.session_state.conversation_id,
                            "title": title.strip(),
                            "description": ticket_description,
                            "category": category,
                            "priority": priority,
                        },
                    )
                    if ticket:
                        st.success(f"Ticket {ticket['ticket_id']} created • Status: {ticket['status']}")
                        st.session_state.show_ticket_form = False


elif page in ("My Tickets", "Ticket Queue"):
    st.title(page)
    tickets = api("GET", "/api/v1/tickets") or []
    if page == "Ticket Queue":
        statuses = ["All", "Open", "Assigned", "In Progress", "Waiting for Employee", "Resolved", "Closed"]
        status_filter = st.selectbox("Status", statuses)
        if status_filter != "All":
            tickets = [ticket for ticket in tickets if ticket["status"] == status_filter]
    if not tickets:
        st.info("No tickets are available.")
    for ticket in tickets:
        with st.expander(f"{ticket['ticket_id']}  |  {ticket['title']}", expanded=False):
            detail = api("GET", f"/api/v1/tickets/{ticket['ticket_id']}")
            if not detail:
                continue
            c1, c2, c3 = st.columns(3)
            c1.metric("Status", detail["status"])
            c2.metric("Priority", detail["priority"])
            c3.metric("Category", detail["category"])
            st.write(detail["description"])
            if detail.get("conversation"):
                st.markdown("**Related conversation**")
                for message in detail["conversation"][-6:]:
                    st.caption(f"{message['sender']}: {message['content'][:500]}")
            if role in ("Agent", "Administrator"):
                status = st.selectbox("Update status", ["Open", "Assigned", "In Progress", "Waiting for Employee", "Resolved", "Closed"], index=["Open", "Assigned", "In Progress", "Waiting for Employee", "Resolved", "Closed"].index(detail["status"]), key=f"status-{ticket['ticket_id']}")
                agents = api("GET", "/api/v1/admin/users") if role == "Administrator" else None
                assigned_to = st.text_input("Assigned agent user ID", value=detail["assigned_to"] or "", key=f"assign-{ticket['ticket_id']}")
                resolution = st.text_area("Resolution notes", value=detail["resolution_notes"] or "", key=f"resolution-{ticket['ticket_id']}")
                if st.button("Save updates", key=f"save-{ticket['ticket_id']}"):
                    result = api("PATCH", f"/api/v1/tickets/{ticket['ticket_id']}", json={"status": status, "assigned_to": assigned_to or None, "resolution_notes": resolution})
                    if result:
                        st.success("Ticket updated")
                        st.rerun()
            comment = st.text_input("Add comment", key=f"comment-{ticket['ticket_id']}")
            internal = st.checkbox("Internal note", key=f"internal-{ticket['ticket_id']}") if role in ("Agent", "Administrator") else False
            if st.button("Post", key=f"post-{ticket['ticket_id']}") and comment:
                if api("POST", f"/api/v1/tickets/{ticket['ticket_id']}/comments", json={"content": comment, "internal": internal}):
                    st.success("Comment added")
                    st.rerun()


elif page == "Dashboard":
    st.title("Administration")
    metrics = api("GET", "/api/v1/admin/metrics") or {}
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Tickets", metrics.get("ticket_count", 0))
    c2.metric("Conversations", metrics.get("conversation_count", 0))
    c3.metric("Documents", metrics.get("document_count", 0))
    c4.metric("Failed indexing", metrics.get("failed_documents", 0))
    left, right = st.columns(2)
    with left:
        st.markdown("#### Tickets by status")
        st.bar_chart(metrics.get("status_counts", {}))
    with right:
        st.markdown("#### Issue categories")
        st.bar_chart(metrics.get("category_counts", {}))


elif page == "Users":
    st.title("User and Role Management")
    users = api("GET", "/api/v1/admin/users") or []
    for item in users:
        c1, c2, c3, c4 = st.columns([2, 2.2, 1.5, 0.8])
        c1.write(item["name"])
        c2.write(item["email"])
        role = c3.selectbox("Role", ["Employee", "Agent", "Administrator"], index=["Employee", "Agent", "Administrator"].index(item["role"]), key=f"role-{item['user_id']}", label_visibility="collapsed")
        if c4.button("Save", key=f"save-user-{item['user_id']}"):
            if api("PATCH", f"/api/v1/admin/users/{item['user_id']}", json={"role": role}):
                st.success("User updated")
                st.rerun()
