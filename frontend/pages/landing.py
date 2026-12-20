import streamlit as st


st.set_page_config(
    page_title="ITAssist - AI-Powered IT Support",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
.stApp { background: #FFFFFF; }
.stAppHeader, [data-testid="stToolbar"], [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { display: none !important; }
.block-container, [data-testid="stMainBlockContainer"] { max-width: none !important; padding: 0 !important; margin: 0 !important; }
[data-testid="stMain"] { height: 100vh !important; overflow-y: auto !important; overflow-x: hidden !important; }
</style>
""",
    unsafe_allow_html=True,
)

st.html(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
  --navy: #101A2C;
  --midnight: #16243A;
  --royal: #4263EB;
  --electric: #5B8CFF;
  --lavender: #EEF0FF;
  --white: #FFFFFF;
  --background: #F7F8FC;
  --text: #182235;
  --muted: #68758A;
  --border: #E5E9F2;
  --success: #19A974;
}

html { scroll-behavior: smooth; }
body, .stApp {
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: var(--text);
  background: var(--white);
}
.stApp > header { display: none; }
.block-container { max-width: none !important; padding: 0 !important; }
[data-testid="stSidebar"], [data-testid="stToolbar"] { display: none; }
.main > div { max-width: none; padding: 0; }

.landing-page { width: 100%; overflow-x: hidden; background: var(--white); }
.landing-page * { box-sizing: border-box; }
.landing-page a { text-decoration: none; }
.landing-page section { scroll-margin-top: 78px; }
.landing-page a:focus-visible, .landing-page label:focus-visible {
  outline: 3px solid rgba(91,140,255,.35);
  outline-offset: 3px;
}
.container { width: min(1180px, calc(100% - 48px)); margin: 0 auto; }

.site-header {
  position: sticky; top: 0; z-index: 100; height: 72px;
  background: rgba(255,255,255,.96); border-bottom: 1px solid var(--border);
  backdrop-filter: blur(12px);
}
.nav-wrap { height: 72px; display: flex; align-items: center; justify-content: space-between; gap: 24px; }
.brand { display: flex; align-items: center; gap: 10px; color: var(--navy); }
.brand-mark {
  width: 38px; height: 38px; border-radius: 9px; display: grid; place-items: center;
  color: white; background: linear-gradient(135deg, #4263EB, #5B8CFF);
  box-shadow: 0 7px 18px rgba(66,99,235,.18);
}
.brand-copy strong { display: block; font-size: 18px; line-height: 1.05; letter-spacing: -.3px; }
.brand-copy span { display: block; margin-top: 4px; color: var(--muted); font-size: 10px; font-weight: 700; text-transform: uppercase; letter-spacing: .8px; }
.nav-links { display: flex; align-items: center; gap: 26px; }
.nav-links a { color: #4E5A70; font-size: 14px; font-weight: 600; transition: color .2s ease; }
.nav-links a:hover { color: var(--royal); }
.nav-actions { display: flex; align-items: center; gap: 9px; }
.btn {
  min-height: 42px; display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  border-radius: 7px; padding: 0 17px; font-size: 14px; font-weight: 700;
  transition: transform .18s ease, box-shadow .18s ease, background .18s ease;
}
.btn:hover { transform: translateY(-1px); }
.btn-secondary { color: var(--text); border: 1px solid var(--border); background: white; }
.btn-primary { color: white; border: 1px solid var(--royal); background: var(--royal); box-shadow: 0 8px 20px rgba(66,99,235,.16); }
.btn-primary:hover { background: #3657DC; box-shadow: 0 10px 24px rgba(66,99,235,.22); }
.btn-outline { color: var(--royal); border: 1px solid #CDD6FA; background: white; }
.nav-toggle, .nav-toggle-label { display: none; }

.hero {
  position: relative; min-height: 650px; display: flex; align-items: center;
  background: linear-gradient(145deg, #FBFCFF 0%, #F5F7FD 70%, #F1F4FF 100%);
  border-bottom: 1px solid var(--border);
}
.hero-grid { display: grid; grid-template-columns: 46% 54%; align-items: center; gap: 20px; padding: 68px 0 58px; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 8px; height: 30px; padding: 0 11px;
  border: 1px solid #DDE3FA; border-radius: 999px; background: #F7F8FF;
  color: #5069C7; font-size: 11px; font-weight: 800; letter-spacing: .75px;
}
.hero h1 {
  max-width: 620px; margin: 20px 0 18px; font-size: clamp(44px, 5vw, 66px);
  line-height: 1.04; letter-spacing: -3px; color: var(--navy);
}
.gradient-text {
  background: linear-gradient(100deg, #4263EB 10%, #6688F7 90%);
  -webkit-background-clip: text; background-clip: text; color: transparent;
}
.hero-copy { max-width: 590px; margin: 0 0 28px; color: var(--muted); font-size: 18px; line-height: 1.72; }
.hero-actions { display: flex; gap: 12px; }
.trust-list { display: flex; flex-wrap: wrap; gap: 18px; margin-top: 24px; }
.trust-item { display: flex; align-items: center; gap: 7px; color: #59667A; font-size: 12px; font-weight: 650; }
.trust-dot { width: 16px; height: 16px; border-radius: 50%; display: grid; place-items: center; background: #E9F8F2; color: var(--success); }

.product-stage { position: relative; min-height: 580px; display: flex; align-items: center; justify-content: flex-end; }
.product-window {
  width: 94%; height: 560px; overflow: hidden; border: 1px solid #DCE3EF; border-radius: 12px;
  background: white; box-shadow: 0 28px 70px rgba(29,51,92,.16);
}
.window-bar { height: 48px; display: flex; align-items: center; justify-content: space-between; padding: 0 16px; border-bottom: 1px solid var(--border); }
.window-brand { display: flex; align-items: center; gap: 9px; font-size: 13px; font-weight: 800; }
.mini-logo { width: 26px; height: 26px; display: grid; place-items: center; border-radius: 7px; background: var(--royal); color: white; }
.online { display: flex; align-items: center; gap: 6px; color: #547064; font-size: 10px; font-weight: 700; }
.online i { width: 7px; height: 7px; border-radius: 50%; background: var(--success); box-shadow: 0 0 0 3px #EAF7F1; }
.chat-area { display: grid; grid-template-columns: 145px 1fr; height: 512px; }
.chat-sidebar { border-right: 1px solid var(--border); background: #FAFBFD; padding: 14px 10px; }
.chat-sidebar-title { margin: 2px 6px 12px; color: #8A95A8; font-size: 9px; font-weight: 800; text-transform: uppercase; letter-spacing: .7px; }
.side-button { height: 34px; display: flex; align-items: center; gap: 7px; padding: 0 8px; border-radius: 6px; color: #657187; font-size: 10px; font-weight: 700; }
.side-button.active { color: var(--royal); background: var(--lavender); }
.conversation { display: flex; flex-direction: column; padding: 14px 18px 12px; overflow: hidden; }
.conversation-heading { display: flex; align-items: center; justify-content: space-between; padding-bottom: 10px; border-bottom: 1px solid #EEF1F6; color: #7B8799; font-size: 9px; }
.conversation-heading strong { color: var(--text); font-size: 11px; }
.message-scroll { flex: 1; overflow: hidden; padding: 10px 2px 4px; }
.message-row { display: flex; align-items: flex-start; margin: 11px 0; }
.message-row.user { justify-content: flex-end; }
.chat-avatar { width: 30px; height: 30px; flex: 0 0 auto; display: grid; place-items: center; margin-right: 8px; border-radius: 50%; background: linear-gradient(135deg, #4263EB, #5B8CFF); color: white; font-size: 12px; box-shadow: 0 5px 12px rgba(66,99,235,.18); }
.user-avatar { width: 30px; height: 30px; flex: 0 0 auto; display: grid; place-items: center; margin-left: 8px; border-radius: 50%; background: #EAF0F7; color: #526176; font-size: 11px; font-weight: 800; }
.bubble { max-width: 78%; border-radius: 10px; padding: 10px 12px; font-size: 10px; line-height: 1.52; }
.bubble.user { background: #4263EB; color: white; border-bottom-right-radius: 3px; }
.bubble.assistant { border: 1px solid var(--border); background: #F8FAFD; color: #465269; border-bottom-left-radius: 3px; }
.bubble strong { display: block; color: var(--text); margin-bottom: 5px; }
.bubble.user strong { color: white; }
.message-meta { display: block; margin-top: 5px; color: #98A4B5; font-size: 8px; text-align: right; }
.bubble.user .message-meta { color: #DDE6FF; }
.typing-dots { display: inline-flex; gap: 3px; align-items: center; height: 12px; }
.typing-dots i { width: 4px; height: 4px; border-radius: 50%; background: #8E9AAC; }
.chat-input { height: 46px; display: flex; align-items: center; justify-content: space-between; margin-top: 14px; padding: 0 7px 0 12px; border: 1px solid var(--border); border-radius: 8px; color: #9AA4B4; font-size: 10px; }
.send-button { width: 32px; height: 32px; display: grid; place-items: center; border-radius: 6px; background: var(--royal); color: white; }
.float-card {
  position: absolute; z-index: 3; display: flex; align-items: center; gap: 10px;
  min-width: 190px; padding: 11px 12px; border: 1px solid var(--border); border-radius: 9px;
  background: rgba(255,255,255,.98); box-shadow: 0 16px 35px rgba(29,51,92,.12);
}
.float-card.ai { left: -10px; bottom: 58px; }
.float-card.kb { right: -6px; top: 70px; }
.float-icon { width: 34px; height: 34px; display: grid; place-items: center; border-radius: 7px; background: var(--lavender); color: var(--royal); }
.float-card strong { display: block; font-size: 11px; }
.float-card span { display: block; margin-top: 3px; color: var(--muted); font-size: 9px; }

.value-strip { background: #F9FAFD; border-bottom: 1px solid var(--border); }
.value-grid { display: grid; grid-template-columns: repeat(4,1fr); }
.value-item { min-height: 92px; display: flex; align-items: center; gap: 12px; padding: 20px 28px; border-right: 1px solid var(--border); }
.value-item:first-child { border-left: 1px solid var(--border); }
.value-icon { width: 36px; height: 36px; flex: 0 0 auto; display: grid; place-items: center; border-radius: 8px; background: #EDF2FF; color: var(--royal); }
.value-item strong { font-size: 13px; }

.section { padding: 92px 0; }
.section-heading { max-width: 720px; margin: 0 auto 42px; text-align: center; }
.section-heading h2 { margin: 0 0 12px; color: var(--navy); font-size: clamp(34px,4vw,46px); line-height: 1.12; letter-spacing: -1.8px; }
.section-heading p { margin: 0; color: var(--muted); font-size: 17px; line-height: 1.7; }
.section-heading.left { margin: 0 0 34px; text-align: left; }

.problem-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 18px; }
.problem-card { min-height: 230px; padding: 28px; border: 1px solid var(--border); border-radius: 10px; background: white; }
.problem-icon, .feature-icon { width: 44px; height: 44px; display: grid; place-items: center; border-radius: 9px; background: #EEF2FF; color: var(--royal); }
.problem-card h3, .feature-card h3 { margin: 21px 0 9px; color: var(--text); font-size: 17px; }
.problem-card p, .feature-card p { margin: 0; color: var(--muted); font-size: 14px; line-height: 1.68; }

.features-section { background: #F8F9FC; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); }
.feature-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; }
.feature-card { min-height: 220px; padding: 26px; border: 1px solid var(--border); border-radius: 10px; background: white; box-shadow: 0 5px 18px rgba(29,51,92,.025); transition: transform .22s ease, box-shadow .22s ease, border-color .22s ease; }
.feature-card:hover { transform: translateY(-4px); border-color: #CAD4F4; box-shadow: 0 16px 32px rgba(29,51,92,.08); }

.workflow { display: grid; grid-template-columns: repeat(5,1fr); position: relative; }
.workflow::before { content: ""; position: absolute; left: 10%; right: 10%; top: 31px; height: 1px; background: #DDE3F1; }
.workflow-step { position: relative; z-index: 1; text-align: center; padding: 0 16px; }
.step-number { width: 62px; height: 62px; display: grid; place-items: center; margin: 0 auto 18px; border: 7px solid white; border-radius: 50%; background: var(--royal); color: white; font-size: 13px; font-weight: 800; box-shadow: 0 0 0 1px #D9E0F4; }
.workflow-step h3 { margin: 0 0 8px; font-size: 14px; }
.workflow-step p { margin: 0; color: var(--muted); font-size: 12px; line-height: 1.65; }

.tech-section { padding: 58px 0; background: var(--navy); }
.tech-heading { text-align: center; color: white; }
.tech-heading h2 { margin: 0 0 10px; font-size: 34px; letter-spacing: -1.2px; }
.tech-heading p { margin: 0 auto 28px; max-width: 720px; color: #BDC7D8; line-height: 1.65; }
.tech-grid { display: grid; grid-template-columns: repeat(8,1fr); gap: 10px; }
.tech-item { min-height: 74px; display: grid; place-items: center; text-align: center; border: 1px solid rgba(255,255,255,.11); border-radius: 8px; background: rgba(255,255,255,.045); color: white; font-size: 12px; font-weight: 750; }
.tech-item span { display: block; width: 28px; height: 28px; margin: 0 auto 6px; border-radius: 7px; background: rgba(91,140,255,.16); color: #AFC3FF; line-height: 28px; }

.knowledge-grid { display: grid; grid-template-columns: 42% 58%; align-items: center; gap: 50px; }
.benefit-list { display: grid; gap: 13px; margin-top: 22px; }
.benefit { display: flex; align-items: center; gap: 10px; color: #465269; font-size: 14px; font-weight: 650; }
.benefit-check { width: 22px; height: 22px; display: grid; place-items: center; border-radius: 50%; background: #EAF8F2; color: var(--success); }
.process-panel { min-height: 390px; padding: 24px; border: 1px solid var(--border); border-radius: 12px; background: #FAFBFE; }
.document-row { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; }
.document-card { display: flex; align-items: center; gap: 8px; min-height: 58px; padding: 8px; border: 1px solid var(--border); border-radius: 7px; background: white; font-size: 9px; font-weight: 700; }
.pdf-icon { width: 30px; height: 36px; display: grid; place-items: center; flex: 0 0 auto; border-radius: 4px; background: #FFF0F0; color: #D95B5B; font-size: 8px; }
.pipeline { display: grid; grid-template-columns: repeat(6,1fr); align-items: center; margin-top: 54px; }
.pipe-step { position: relative; text-align: center; font-size: 9px; font-weight: 750; color: #556176; }
.pipe-node { width: 54px; height: 54px; display: grid; place-items: center; margin: 0 auto 10px; border: 1px solid #DDE4F2; border-radius: 9px; background: white; color: var(--royal); box-shadow: 0 8px 18px rgba(29,51,92,.05); }
.pipe-step:not(:last-child)::after { content: "›"; position: absolute; top: 16px; right: -9px; color: #A7B0BF; font-size: 22px; }

.escalation { background: var(--lavender); border-top: 1px solid #E2E5F8; border-bottom: 1px solid #E2E5F8; }
.escalation-grid { display: grid; grid-template-columns: 38% 62%; align-items: center; gap: 38px; }
.escalation-copy p { color: var(--muted); line-height: 1.7; }
.compare-grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 12px; }
.compare-card { min-height: 220px; padding: 24px; border: 1px solid #DDE3F2; border-radius: 10px; background: white; }
.compare-card h3 { display: flex; align-items: center; gap: 8px; margin: 0 0 18px; font-size: 16px; }
.compare-card ul { margin: 0; padding: 0; list-style: none; }
.compare-card li { position: relative; margin: 12px 0; padding-left: 18px; color: var(--muted); font-size: 13px; line-height: 1.5; }
.compare-card li::before { content: "✓"; position: absolute; left: 0; color: var(--success); font-weight: 800; }
.memory-grid { display: grid; grid-template-columns: 42% 58%; align-items: center; gap: 48px; }
.memory-copy p { color: var(--muted); line-height: 1.72; }
.memory-panel { padding: 22px; border: 1px solid var(--border); border-radius: 10px; background: #FAFBFD; }
.memory-message { max-width: 78%; margin: 9px 0; padding: 11px 13px; border-radius: 8px; font-size: 12px; line-height: 1.55; }
.memory-message.employee { margin-left: auto; background: #EEF2FF; color: #3E4E70; }
.memory-message.assistant { border: 1px solid var(--border); background: white; color: #526078; }
.memory-label { display: inline-block; margin-bottom: 5px; color: var(--royal); font-size: 9px; font-weight: 800; text-transform: uppercase; letter-spacing: .5px; }
.ticket-preview { max-width: 360px; margin: 22px auto 0; padding: 18px; border: 1px solid var(--border); border-radius: 9px; background: #FAFBFD; box-shadow: 0 12px 28px rgba(29,51,92,.07); }
.ticket-preview-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px; }
.ticket-preview-header strong { font-size: 13px; }
.ticket-status { padding: 5px 8px; border-radius: 999px; background: #FFF4E5; color: #A46A16; font-size: 9px; font-weight: 800; }
.ticket-preview dl { display: grid; grid-template-columns: 84px 1fr; gap: 8px; margin: 0; font-size: 11px; }
.ticket-preview dt { color: var(--muted); }
.ticket-preview dd { margin: 0; color: var(--text); font-weight: 650; }
.sample-label { display: block; margin-top: 9px; color: #929CAA; font-size: 9px; text-align: center; }
.benefit-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 16px; }
.benefit-card { min-height: 190px; padding: 24px; border: 1px solid var(--border); border-radius: 10px; background: white; }
.benefit-card h3 { margin: 18px 0 8px; font-size: 15px; }
.benefit-card p { margin: 0; color: var(--muted); font-size: 13px; line-height: 1.65; }
.benefit-icon { width: 36px; height: 36px; display: grid; place-items: center; border-radius: 8px; background: #EEF2FF; color: var(--royal); font-weight: 800; }

.faq-list { max-width: 820px; margin: 0 auto; border-top: 1px solid var(--border); }
.faq-list details { border-bottom: 1px solid var(--border); }
.faq-list summary { position: relative; min-height: 72px; display: flex; align-items: center; cursor: pointer; list-style: none; padding-right: 36px; color: var(--text); font-size: 15px; font-weight: 750; }
.faq-list summary::-webkit-details-marker { display: none; }
.faq-list summary::after { content: "+"; position: absolute; right: 4px; width: 28px; height: 28px; display: grid; place-items: center; border: 1px solid var(--border); border-radius: 50%; color: var(--royal); }
.faq-list details[open] summary::after { content: "−"; }
.faq-answer { max-width: 760px; padding: 0 36px 22px 0; color: var(--muted); font-size: 14px; line-height: 1.72; }

.final-cta { padding: 82px 0; background: linear-gradient(135deg, var(--navy), #1A2B49); color: white; }
.cta-inner { text-align: center; }
.cta-inner h2 { margin: 0 0 12px; font-size: 42px; letter-spacing: -1.6px; }
.cta-inner p { max-width: 680px; margin: 0 auto 26px; color: #BEC8D8; line-height: 1.7; }
.cta-inner .btn-primary { background: #5579F1; border-color: #5579F1; }

.footer { padding: 54px 0 28px; background: #0D1728; color: #C8D0DC; }
.footer-grid { display: grid; grid-template-columns: 2fr 1fr 1fr 1.4fr; gap: 48px; }
.footer .brand { color: white; }
.footer-column h4 { margin: 3px 0 16px; color: white; font-size: 12px; text-transform: uppercase; letter-spacing: .7px; }
.footer-column a { display: block; margin: 9px 0; color: #ABB6C7; font-size: 13px; }
.footer-column a:hover { color: white; }
.footer-brand p { max-width: 280px; margin: 16px 0 0; color: #ABB6C7; font-size: 13px; line-height: 1.65; }
.copyright { margin-top: 38px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,.08); color: #8996A8; font-size: 11px; }

@media (max-width: 1050px) {
  .nav-links { gap: 14px; }
  .hero-grid { grid-template-columns: 48% 52%; }
  .hero h1 { font-size: 50px; }
  .chat-sidebar { display: none; }
  .chat-area { grid-template-columns: 1fr; }
  .tech-grid { grid-template-columns: repeat(4,1fr); }
  .footer-grid { grid-template-columns: 2fr 1fr 1fr; }
  .footer-column.project { grid-column: 1 / -1; }
}

@media (max-width: 820px) {
  .container { width: min(100% - 32px, 680px); }
  .nav-links, .nav-actions { display: none; }
  .nav-toggle-label { display: grid; width: 40px; height: 40px; place-items: center; border: 1px solid var(--border); border-radius: 7px; color: var(--text); cursor: pointer; }
  .nav-toggle:checked ~ .nav-links {
    position: absolute; display: grid; left: 16px; right: 16px; top: 64px; gap: 0;
    padding: 8px; border: 1px solid var(--border); border-radius: 8px; background: white;
    box-shadow: 0 16px 35px rgba(29,51,92,.12);
  }
  .nav-toggle:checked ~ .nav-links a { padding: 13px; }
  .hero { min-height: auto; }
  .hero-grid { grid-template-columns: 1fr; padding: 58px 0 46px; }
  .hero-copy { max-width: 680px; }
  .product-stage { min-height: 460px; margin-top: 10px; }
  .product-window { width: 100%; }
  .value-grid { grid-template-columns: repeat(2,1fr); }
  .value-item:nth-child(3), .value-item:nth-child(4) { border-top: 1px solid var(--border); }
  .problem-grid, .feature-grid { grid-template-columns: repeat(2,1fr); }
  .workflow { grid-template-columns: 1fr; gap: 16px; }
  .workflow::before { left: 31px; top: 20px; bottom: 20px; width: 1px; height: auto; right: auto; }
  .workflow-step { display: grid; grid-template-columns: 62px 1fr; text-align: left; align-items: center; column-gap: 18px; }
  .step-number { margin: 0; }
  .workflow-step div:last-child { padding: 14px 0; }
  .knowledge-grid, .escalation-grid { grid-template-columns: 1fr; }
  .memory-grid { grid-template-columns: 1fr; }
  .benefit-grid { grid-template-columns: repeat(2,1fr); }
  .escalation-copy { margin-bottom: 12px; }
  .footer-grid { grid-template-columns: 2fr 1fr 1fr; }
}

@media (max-width: 560px) {
  .container { width: calc(100% - 28px); }
  .brand-copy span { display: none; }
  .hero h1 { font-size: 41px; letter-spacing: -2px; }
  .hero-copy { font-size: 16px; }
  .hero-actions { flex-direction: column; }
  .hero-actions .btn { width: 100%; }
  .trust-list { display: grid; grid-template-columns: 1fr; gap: 8px; }
  .product-stage { min-height: 390px; }
  .product-window { height: 350px; }
  .chat-area { height: 302px; }
  .float-card.ai { left: -4px; bottom: 28px; }
  .float-card.kb { right: -4px; top: 52px; }
  .value-grid { grid-template-columns: 1fr; }
  .value-item { border-left: 1px solid var(--border); border-top: 1px solid var(--border); }
  .value-item:first-child { border-top: none; }
  .section { padding: 68px 0; }
  .section-heading h2 { font-size: 34px; }
  .problem-grid, .feature-grid { grid-template-columns: 1fr; }
  .problem-card, .feature-card { min-height: auto; }
  .tech-section { padding: 48px 0; }
  .tech-grid { grid-template-columns: repeat(2,1fr); }
  .knowledge-grid { gap: 28px; }
  .document-row { grid-template-columns: 1fr; }
  .process-panel { min-height: 500px; }
  .pipeline { grid-template-columns: 1fr; gap: 18px; margin-top: 28px; }
  .pipe-step { display: grid; grid-template-columns: 54px 1fr; align-items: center; text-align: left; gap: 12px; }
  .pipe-node { margin: 0; }
  .pipe-step:not(:last-child)::after { content: "⌄"; top: 48px; left: 18px; right: auto; }
  .compare-grid { grid-template-columns: 1fr; }
  .benefit-grid { grid-template-columns: 1fr; }
  .final-cta { padding: 64px 0; }
  .cta-inner h2 { font-size: 34px; }
  .footer-grid { grid-template-columns: 1fr 1fr; gap: 32px 20px; }
  .footer-brand, .footer-column.project { grid-column: 1 / -1; }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { transition-duration: .01ms !important; }
}
</style>

<div class="landing-page">
  <header class="site-header">
    <div class="container nav-wrap">
      <a class="brand" href="#home" aria-label="ITAssist home">
        <span class="brand-mark">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 3l2.1 5.1L19 10l-4.9 1.9L12 17l-2.1-5.1L5 10l4.9-1.9L12 3z" fill="currentColor"/><circle cx="18.5" cy="17.5" r="2.5" fill="currentColor"/></svg>
        </span>
        <span class="brand-copy"><strong>ITAssist</strong><span>AI Helpdesk Platform</span></span>
      </a>
      <input class="nav-toggle" type="checkbox" id="nav-toggle" aria-label="Toggle navigation">
      <label class="nav-toggle-label" for="nav-toggle" aria-hidden="true">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </label>
      <nav class="nav-links" aria-label="Primary navigation">
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#features">Features</a>
        <a href="#how-it-works">How It Works</a>
        <a href="#technology">Technology</a>
        <a href="#faq">FAQ</a>
      </nav>
      <div class="nav-actions">
        <a class="btn btn-secondary" href="/login" target="_top">Sign In</a>
        <a class="btn btn-secondary" href="/demo" target="_top">Try Demo</a>
        <a class="btn btn-primary" href="/dashboard" target="_top">Go to Dashboard <span aria-hidden="true">→</span></a>
      </div>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="container hero-grid">
        <div>
          <div class="eyebrow">✦&nbsp; AI-POWERED IT SUPPORT PLATFORM</div>
          <h1>IT Support, <span class="gradient-text">Reimagined with Intelligence.</span></h1>
          <p class="hero-copy">Meet ITAssist – your intelligent IT helpdesk assistant. Get instant guidance for everyday technical problems, keep the conversation context, and connect with human support whenever you need it.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="/demo" target="_top">Try Demo <span aria-hidden="true">→</span></a>
            <a class="btn btn-secondary" href="/signup" target="_top">Create Account</a>
            <a class="btn btn-outline" href="#features">Explore Features</a>
          </div>
          <div class="trust-list">
            <span class="trust-item"><span class="trust-dot">✓</span>AI-powered assistance</span>
            <span class="trust-item"><span class="trust-dot">✓</span>Contextual Conversations</span>
            <span class="trust-item"><span class="trust-dot">✓</span>Seamless Human Escalation</span>
          </div>
        </div>
        <div class="product-stage" aria-label="ITAssist chatbot interface preview">
          <div class="float-card ai">
            <span class="float-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l1.7 4.3L18 9l-4.3 1.7L12 15l-1.7-4.3L6 9l4.3-1.7L12 3z"/><circle cx="18" cy="17" r="3"/></svg>
            </span>
            <span><strong>Support Status</strong><span>AI Assistant Ready.</span></span>
          </div>
          <div class="float-card kb">
            <span class="float-icon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 3h9l3 3v15H6z"/><path d="M15 3v4h4M9 12h6M9 16h4"/></svg>
            </span>
            <span><strong>Conversation Context</strong><span>Previous details remembered.</span></span>
          </div>
          <div class="product-window">
            <div class="window-bar">
              <div class="window-brand"><span class="mini-logo">✦</span>ITAssist</div>
              <div class="online"><i></i> AI Assistant Online</div>
            </div>
            <div class="chat-area">
              <aside class="chat-sidebar">
                <div class="side-button active">＋ &nbsp;New chat</div>
                <div class="chat-sidebar-title">Recent chats</div>
                <div class="side-button">Wi-Fi connection</div>
                <div class="side-button">Email sign-in</div>
                <div class="side-button">VPN access</div>
              </aside>
              <div class="conversation">
                <div class="conversation-heading"><strong>IT support conversation</strong><span>Today · 10:32 AM</span></div>
                <div class="message-scroll">
                  <div class="message-row user">
                    <div class="bubble user"><strong>You</strong>My laptop is unable to connect to the office Wi-Fi. Can you help?<span class="message-meta">10:32 AM · Read</span></div>
                    <span class="user-avatar">AK</span>
                  </div>
                  <div class="message-row">
                    <span class="chat-avatar">
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l1.7 4.3L18 9l-4.3 1.7L12 15l-1.7-4.3L6 9l4.3-1.7L12 3z"/><circle cx="18" cy="17" r="3"/></svg>
                    </span>
                    <div class="bubble assistant">
                      <strong>ITAssist</strong>
                      Absolutely — let’s narrow this down. Is the issue only on your laptop, or are other coworkers also unable to connect?
                      <span class="message-meta">10:32 AM</span>
                    </div>
                  </div>
                  <div class="message-row user">
                    <div class="bubble user"><strong>You</strong>Only my laptop. I already restarted it.<span class="message-meta">10:33 AM · Read</span></div>
                    <span class="user-avatar">AK</span>
                  </div>
                  <div class="message-row">
                    <span class="chat-avatar">
                      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l1.7 4.3L18 9l-4.3 1.7L12 15l-1.7-4.3L6 9l4.3-1.7L12 3z"/><circle cx="18" cy="17" r="3"/></svg>
                    </span>
                    <div class="bubble assistant">
                      <strong>ITAssist</strong>
                      Thanks. Since you already restarted, please check the exact Wi-Fi error and whether another network connects.
                      <span class="typing-dots" aria-label="ITAssist is typing"><i></i><i></i><i></i></span>
                    </div>
                  </div>
                </div>
                <div class="chat-input"><span>Ask ITAssist about a workplace IT issue</span><span class="send-button">↑</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="value-strip" aria-label="Core platform capabilities">
      <div class="container value-grid">
        <div class="value-item"><span class="value-icon">✦</span><strong>Intelligent AI Assistance</strong></div>
        <div class="value-item"><span class="value-icon">▤</span><strong>Contextual Guidance</strong></div>
        <div class="value-item"><span class="value-icon">↺</span><strong>Conversation Memory</strong></div>
        <div class="value-item"><span class="value-icon">◉</span><strong>Human Support Escalation</strong></div>
      </div>
    </section>

    <section class="section" id="about">
      <div class="container">
        <div class="section-heading">
          <h2>IT Problems Shouldn't Slow You Down.</h2>
          <p>Everyday technical issues can interrupt productivity. Employees often wait for support, search through lengthy documents, or struggle to find the right solution.</p>
        </div>
        <div class="problem-grid">
          <article class="problem-card">
            <span class="problem-icon">↻</span>
            <h3>Repetitive IT Requests</h3>
            <p>IT teams spend valuable time answering the same questions about connectivity, login access, and software issues.</p>
          </article>
          <article class="problem-card">
            <span class="problem-icon">⌕</span>
            <h3>Scattered Documentation</h3>
            <p>Important troubleshooting instructions are often buried in manuals and documents, making answers difficult to find.</p>
          </article>
          <article class="problem-card">
            <span class="problem-icon">◷</span>
            <h3>Delayed Support</h3>
            <p>Unresolved technical issues can create unnecessary waiting and communication gaps between employees and support teams.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section features-section" id="features">
      <div class="container">
        <div class="section-heading">
          <h2>Everything Your IT Support Needs. In One Place.</h2>
          <p>An intelligent combination of conversational AI, contextual guidance, and human support.</p>
        </div>
        <div class="feature-grid">
          <article class="feature-card"><span class="feature-icon">✦</span><h3>AI-Powered Chatbot</h3><p>Interact with an intelligent assistant that understands natural-language IT questions and provides helpful troubleshooting guidance.</p></article>
          <article class="feature-card"><span class="feature-icon">⌕</span><h3>Contextual IT Guidance</h3><p>Understand the employee’s question and conversation context to provide clear, relevant troubleshooting guidance.</p></article>
          <article class="feature-card"><span class="feature-icon">↔</span><h3>Conversation Memory</h3><p>Maintain useful conversation context so employees can continue discussions without repeatedly explaining their problems.</p></article>
          <article class="feature-card"><span class="feature-icon">▣</span><h3>Structured Ticket Creation</h3><p>When an employee requests human support, ITAssist creates a structured ticket containing the issue details and conversation context.</p></article>
          <article class="feature-card"><span class="feature-icon">◉</span><h3>Human Support Escalation</h3><p>Connect employees with human IT support agents when a problem requires additional investigation or intervention.</p></article>
          <article class="feature-card"><span class="feature-icon">▦</span><h3>Centralized Dashboard</h3><p>Manage conversations, monitor support requests, and review ticket information through a centralized application interface.</p></article>
        </div>
      </div>
    </section>

    <section class="section" id="how-it-works">
      <div class="container">
        <div class="section-heading">
          <h2>From Technical Problem to Resolution.</h2>
          <p>ITAssist simplifies the entire support journey.</p>
        </div>
        <div class="workflow">
          <article class="workflow-step"><div class="step-number">01</div><div><h3>Ask Your Question</h3><p>Employee describes an IT problem through the chatbot.</p></div></article>
          <article class="workflow-step"><div class="step-number">02</div><div><h3>AI Understands</h3><p>The AI analyzes the question and identifies the issue.</p></div></article>
          <article class="workflow-step"><div class="step-number">03</div><div><h3>Understand Context</h3><p>The assistant considers the issue details and conversation history.</p></div></article>
          <article class="workflow-step"><div class="step-number">04</div><div><h3>Get Intelligent Guidance</h3><p>The chatbot provides clear troubleshooting guidance.</p></div></article>
          <article class="workflow-step"><div class="step-number">05</div><div><h3>Escalate When Needed</h3><p>The employee confirms the details and creates a support ticket for human IT support.</p></div></article>
        </div>
      </div>
    </section>

    <section class="tech-section" id="technology">
      <div class="container">
        <div class="tech-heading">
          <h2>Powered by Modern AI Technologies.</h2>
          <p>ITAssist brings together modern AI frameworks, conversational context, and reliable backend technologies.</p>
        </div>
        <div class="tech-grid">
          <div class="tech-item"><div><span>Py</span>Python</div></div>
          <div class="tech-item"><div><span>FA</span>FastAPI</div></div>
          <div class="tech-item"><div><span>Ge</span>Google Gemini</div></div>
          <div class="tech-item"><div><span>SA</span>SQLAlchemy</div></div>
          <div class="tech-item"><div><span>Sq</span>SQLite</div></div>
          <div class="tech-item"><div><span>St</span>Streamlit</div></div>
        </div>
      </div>
    </section>

    <section class="section" id="knowledge-base">
      <div class="container knowledge-grid">
        <div>
          <div class="section-heading left">
            <h2>Answers Powered by Your Knowledge Base.</h2>
            <p>ITAssist is designed to organize approved IT documentation and make guidance easier to find when a knowledge base is connected.</p>
          </div>
          <div class="benefit-list">
            <div class="benefit"><span class="benefit-check">✓</span>Organize approved IT documentation</div>
            <div class="benefit"><span class="benefit-check">✓</span>Keep troubleshooting guidance easy to find</div>
            <div class="benefit"><span class="benefit-check">✓</span>Use document references when knowledge retrieval is enabled</div>
          </div>
        </div>
        <div class="process-panel">
          <div class="document-row">
            <div class="document-card"><span class="pdf-icon">PDF</span><span>WiFi_Troubleshooting.pdf</span></div>
            <div class="document-card"><span class="pdf-icon">PDF</span><span>Login_Guide.pdf</span></div>
            <div class="document-card"><span class="pdf-icon">PDF</span><span>Software_Installation.pdf</span></div>
          </div>
          <div class="pipeline">
            <div class="pipe-step"><span class="pipe-node">↑</span>PDF Upload</div>
            <div class="pipe-step"><span class="pipe-node">T</span>Text Extraction</div>
            <div class="pipe-step"><span class="pipe-node">≡</span>Chunking</div>
            <div class="pipe-step"><span class="pipe-node">•</span>Vector Embeddings</div>
            <div class="pipe-step"><span class="pipe-node">⌕</span>Vector Search</div>
            <div class="pipe-step"><span class="pipe-node">✦</span>AI Answer</div>
          </div>
          <div style="margin-top:24px;padding:12px;border:1px solid #E5E9F2;border-radius:8px;background:white;font-size:10px;line-height:1.6;color:#68758A">
            <strong style="color:#182235">Illustrative example</strong><br>
            The document names shown here are examples only. No PDF is currently uploaded or used by the chatbot.
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="conversation-memory">
      <div class="container memory-grid">
        <div class="memory-copy">
          <div class="section-heading left">
            <h2>Your IT Assistant Remembers the Context.</h2>
            <p>Employees can continue conversations naturally without repeating the same information. ITAssist maintains relevant conversation context to make follow-up interactions more useful.</p>
          </div>
        </div>
        <div class="memory-panel">
          <div class="memory-message employee"><span class="memory-label">Employee</span><br>My office Wi-Fi is not connecting.</div>
          <div class="memory-message assistant"><span class="memory-label">ITAssist</span><br>Let’s troubleshoot your connection.</div>
          <div class="memory-message employee"><span class="memory-label">Employee</span><br>I already restarted my laptop.</div>
          <div class="memory-message assistant"><span class="memory-label">ITAssist</span><br>Thanks for letting me know. Since you have already restarted your laptop, let’s check the network settings next.</div>
        </div>
      </div>
    </section>

    <section class="section escalation" id="escalation">
      <div class="container escalation-grid">
        <div class="escalation-copy">
          <div class="section-heading left">
            <h2>AI When You Need Speed. Humans When You Need Expertise.</h2>
            <p>Not every IT issue can be solved automatically. ITAssist ensures that unresolved problems have a clear path to human support, with relevant conversation context and structured ticket details.</p>
          </div>
          <a class="btn btn-primary" href="/dashboard" target="_top">Explore ITAssist <span>→</span></a>
        </div>
        <div class="compare-grid">
          <article class="compare-card">
            <h3><span class="feature-icon" style="width:36px;height:36px">✦</span>AI Assistant</h3>
            <ul><li>Answers common questions.</li><li>Retrieves documentation.</li><li>Guides troubleshooting.</li></ul>
          </article>
          <article class="compare-card">
            <h3><span class="feature-icon" style="width:36px;height:36px">◉</span>Human IT Support</h3>
            <ul><li>Investigates complex issues.</li><li>Handles cases needing intervention.</li><li>Updates and resolves support tickets.</li></ul>
            <div class="ticket-preview">
              <div class="ticket-preview-header"><strong>Support Ticket Preview</strong><span class="ticket-status">Open</span></div>
              <dl>
                <dt>Ticket ID</dt><dd>IT-2026-001</dd>
                <dt>Category</dt><dd>Network Issue</dd>
                <dt>Priority</dt><dd>Medium</dd>
                <dt>Issue</dt><dd>Office Wi-Fi connectivity problem</dd>
              </dl>
              <span class="sample-label">Illustrative sample ticket</span>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="benefits">
      <div class="container">
        <div class="section-heading">
          <h2>Designed to Make IT Support Smarter.</h2>
        </div>
        <div class="benefit-grid">
          <article class="benefit-card"><span class="benefit-icon">⚡</span><h3>Faster Initial Assistance</h3><p>Employees can get guidance for common IT problems without waiting for manual responses.</p></article>
          <article class="benefit-card"><span class="benefit-icon">▤</span><h3>Contextual Answers</h3><p>Guidance considers the employee’s issue details and prior conversation context.</p></article>
          <article class="benefit-card"><span class="benefit-icon">↔</span><h3>Better Conversation Experience</h3><p>Conversation context makes follow-up questions easier and more natural.</p></article>
          <article class="benefit-card"><span class="benefit-icon">→</span><h3>Smooth Human Escalation</h3><p>Unresolved issues have a structured path to human support.</p></article>
        </div>
      </div>
    </section>

    <section class="section" id="faq">
      <div class="container">
        <div class="section-heading"><h2>Frequently Asked Questions</h2></div>
        <div class="faq-list">
          <details open><summary>What is ITAssist?</summary><div class="faq-answer">ITAssist is an AI-powered IT helpdesk application designed to help employees resolve common technical problems through an intelligent chatbot.</div></details>
          <details><summary>What problems can ITAssist help with?</summary><div class="faq-answer">It can provide guidance for common IT issues such as Wi-Fi connectivity, login problems, software installation, and general troubleshooting.</div></details>
          <details><summary>How does ITAssist keep the conversation useful?</summary><div class="faq-answer">It uses the current conversation history so follow-up questions can be understood without repeating all earlier details.</div></details>
          <details><summary>Does ITAssist remember previous conversations?</summary><div class="faq-answer">It maintains relevant conversation context so employees can ask follow-up questions naturally, depending on the configured memory implementation.</div></details>
          <details><summary>What happens if the chatbot cannot solve an issue?</summary><div class="faq-answer">The application can create a support ticket and escalate the unresolved issue to human IT support.</div></details>
          <details><summary>Who can use ITAssist?</summary><div class="faq-answer">Employees can interact with the chatbot, while authorized IT support personnel can manage escalated support requests according to the implemented application roles.</div></details>
          <details><summary>Is ITAssist a replacement for human IT support?</summary><div class="faq-answer">No. ITAssist helps automate common support interactions while allowing complex problems to be escalated to human support agents.</div></details>
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container cta-inner">
        <h2>Make IT Support Smarter with ITAssist.</h2>
        <p>Get answers, resolve everyday technical issues, and connect with the right support – all through one intelligent platform.</p>
        <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap">
          <a class="btn btn-primary" href="/dashboard" target="_top">Go to ITAssist Dashboard <span>→</span></a>
          <a class="btn btn-secondary" href="/demo" target="_top">Try Demo</a>
          <a class="btn btn-outline" href="#features">Explore Features</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="brand"><span class="brand-mark">✦</span><span class="brand-copy"><strong>ITAssist</strong></span></div>
          <p>Your Intelligent IT Support Assistant.</p>
        </div>
        <div class="footer-column"><h4>Quick Links</h4><a href="#home">Home</a><a href="#about">About</a><a href="#features">Features</a><a href="#how-it-works">How It Works</a><a href="#faq">FAQ</a></div>
        <div class="footer-column"><h4>Platform</h4><a href="#features">AI Chatbot</a><a href="#conversation-memory">Conversation Context</a><a href="#escalation">Support Tickets</a><a href="/login" target="_top">Sign In</a><a href="/demo" target="_top">Try Demo</a><a href="/dashboard" target="_top">Dashboard</a></div>
        <div class="footer-column project"><h4>Project Information</h4><p>An AI-powered IT Helpdesk Agent developed as a final-year engineering project.</p></div>
      </div>
      <div class="copyright">© 2026 ITAssist. All rights reserved.</div>
    </div>
  </footer>
</div>
"""
)
