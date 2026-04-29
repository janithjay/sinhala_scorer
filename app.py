"""
Main Streamlit application for the Offline Sinhala History Answer Scorer.
Topic: Anuradhapura Period - Ancient Sri Lanka
Dark Theme - Modern Redesign v2 (improved contrast & section clarity)
"""

import streamlit as st

from agents.orchestrator import OrchestratorAgent
from questions.questions import QUESTIONS, get_question
from utils.ollama_client import (
    DEFAULT_OLLAMA_MODEL,
    check_model_available,
    check_ollama_running,
)

st.set_page_config(
    page_title="සිංහල ඉතිහාස ලකුණු දෙන්නා",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _inject_styles() -> None:
    st.markdown(
        """
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap" rel="stylesheet">

<style>
/* ─── Design Tokens ───────────────────────────────────────────────── */
:root {
    --bg-base:     #181c2a;   /* was #0d0f17 — lifted, easier on eyes */
    --bg-raised:   #222638;   /* was #151826 — clearly visible cards  */
    --bg-sunken:   #131620;   /* was #0a0c12 — recessed inputs        */
    --bg-hover:    #2a2f48;
    --border:      #363b58;   /* was #252840 — more visible borders   */
    --border-soft: #2a2f44;   /* was #1c1f30 */
    --gold:        #e0b840;   /* slightly brighter gold               */
    --gold-dim:    #a07820;
    --gold-glow:   rgba(224,184,64,0.18);
    --text-hi:     #f5f0e8;   /* near-white headings                  */
    --text-md:     #ccc4b4;   /* was #b8b0a0 — comfortably readable   */
    --text-lo:     #8880a0;   /* was #5e5a72 — labels now visible     */
    --text-xlo:    #50485e;   /* was #32303f — placeholders           */
    --green:       #4ade9a;
    --yellow:      #fad04e;
    --red:         #fc8585;
    --purple:      #a89eff;
    --radius-sm:   8px;
    --radius-md:   12px;
    --radius-lg:   16px;
}

*, *::before, *::after { box-sizing: border-box; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"], .stApp {
    background-color: var(--bg-base) !important;
    color: var(--text-md) !important;
    font-family: 'DM Sans', sans-serif !important;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ─── Sidebar ──────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: #161929 !important;
    border-right: 1px solid var(--border-soft) !important;
}

[data-testid="stSidebar"] * { font-family: 'DM Sans', sans-serif !important; }

.sb-brand {
    display: flex; align-items: center; gap: 12px;
    padding: 4px 0 24px; border-bottom: 1px solid var(--border-soft);
    margin-bottom: 20px;
}

.sb-icon {
    width: 40px; height: 40px;
    background: linear-gradient(135deg, var(--gold), var(--gold-dim));
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; flex-shrink: 0;
    box-shadow: 0 4px 16px var(--gold-glow);
}

.sb-name { font-family: 'Cinzel', serif; font-size: 13px; font-weight: 700; color: var(--text-hi); line-height: 1.2; }
.sb-sub  { font-size: 11px; color: var(--text-lo); margin-top: 2px; }

.sb-section {
    font-size: 10px; font-weight: 600; letter-spacing: 0.14em;
    text-transform: uppercase; color: var(--text-xlo); margin-bottom: 8px; padding-top: 4px;
}

.sb-chip {
    display: flex; align-items: center; gap: 8px;
    padding: 9px 12px; border-radius: var(--radius-sm);
    font-size: 12.5px; font-weight: 500; margin-bottom: 6px; border: 1px solid transparent;
}

.sb-chip-ok   { background: rgba(62,207,142,.08); color: var(--green);  border-color: rgba(62,207,142,.18); }
.sb-chip-warn { background: rgba(245,197,66,.08);  color: var(--yellow); border-color: rgba(245,197,66,.18); }
.sb-chip-err  { background: rgba(248,113,113,.08); color: var(--red);   border-color: rgba(248,113,113,.18); }

.sb-dot { width: 7px; height: 7px; border-radius: 50%; flex-shrink: 0; }
.dot-green  { background: var(--green);  box-shadow: 0 0 6px var(--green); }
.dot-yellow { background: var(--yellow); box-shadow: 0 0 6px var(--yellow); }
.dot-red    { background: var(--red);    box-shadow: 0 0 6px var(--red); }

.sb-stack-row {
    display: flex; align-items: center;
    justify-content: space-between;
    padding: 7px 0; border-bottom: 1px solid var(--border-soft); font-size: 12px;
}

.sb-stack-key { color: var(--text-lo); }
.sb-stack-val { color: var(--text-md); font-weight: 500; }

/* ─── Hero ─────────────────────────────────────────────────────────── */
.hero {
    position: relative; overflow: hidden;
    background: linear-gradient(130deg, #1a1e38 0%, #1e2238 55%, #172028 100%);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 36px 44px; margin-bottom: 24px;
}

.hero::before {
    content: ''; position: absolute; top: -100px; right: -60px;
    width: 340px; height: 340px;
    background: radial-gradient(circle, rgba(212,168,42,.14) 0%, transparent 65%);
    pointer-events: none;
}

.hero-eyebrow {
    display: inline-flex; align-items: center; gap: 6px;
    font-size: 11px; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase;
    color: var(--gold); background: rgba(212,168,42,.08);
    border: 1px solid rgba(212,168,42,.22);
    padding: 4px 14px; border-radius: 20px; margin-bottom: 14px;
}

.hero-title {
    font-family: 'Cinzel', serif;
    font-size: 30px; font-weight: 700;
    color: var(--text-hi); line-height: 1.25; margin-bottom: 10px;
}

.hero-sub {
    font-size: 13.5px; color: var(--text-lo);
    font-weight: 300; max-width: 560px; line-height: 1.6;
}

/* ─── Status Bar ──────────────────────────────────────────────────── */
.status-bar { display: flex; gap: 10px; margin-bottom: 28px; flex-wrap: wrap; }

.status-pill {
    flex: 1; min-width: 200px;
    display: flex; align-items: center; gap: 10px;
    padding: 12px 18px; border-radius: var(--radius-md);
    font-size: 13px; font-weight: 500; border: 1px solid transparent;
}

.sp-ok   { background: rgba(62,207,142,.06);  border-color: rgba(62,207,142,.14);  color: #5ddfaa; }
.sp-warn { background: rgba(245,197,66,.06);   border-color: rgba(245,197,66,.14);  color: #e8b93e; }
.sp-info { background: rgba(155,140,255,.06);  border-color: rgba(155,140,255,.14); color: #a89ef7; }

/* ─── Panel Cards ─────────────────────────────────────────────────── */
.panel {
    background: var(--bg-raised);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 24px 28px 28px;
}

.panel-header {
    display: flex; align-items: center; gap: 12px;
    padding-bottom: 16px; border-bottom: 1px solid var(--border-soft); margin-bottom: 20px;
}

.panel-step-badge {
    width: 28px; height: 28px;
    background: rgba(212,168,42,.1);
    border: 1px solid rgba(212,168,42,.28);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 12px; font-weight: 700; color: var(--gold); flex-shrink: 0;
}

.panel-title     { font-family: 'Cinzel', serif; font-size: 15px; font-weight: 600; color: var(--text-hi); }
.panel-title-sub { font-size: 11px; color: var(--text-lo); font-weight: 300; margin-top: 1px; }

/* ─── Question Block ──────────────────────────────────────────────── */
.q-block {
    background: var(--bg-sunken);
    border: 1px solid var(--border-soft);
    border-left: 3px solid var(--gold);
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
    padding: 16px 18px; margin-bottom: 14px;
}

.q-sinhala { font-size: 15px; color: var(--text-hi); line-height: 1.8; margin-bottom: 8px; }
.q-english { font-size: 12px; color: var(--text-lo); font-style: italic; line-height: 1.5; }

/* ─── Marking Guide ───────────────────────────────────────────────── */
.guide-row {
    display: flex; align-items: flex-start;
    justify-content: space-between; gap: 12px;
    padding: 10px 12px; border-radius: var(--radius-sm);
    background: var(--bg-sunken); border: 1px solid var(--border-soft); margin-bottom: 6px;
}

.guide-name { font-size: 13px; font-weight: 500; color: var(--text-hi); margin-bottom: 3px; }
.guide-desc { font-size: 11.5px; color: var(--text-lo); line-height: 1.45; }
.guide-pts  {
    background: rgba(212,168,42,.1); color: var(--gold);
    border: 1px solid rgba(212,168,42,.22);
    border-radius: 6px; padding: 3px 10px;
    font-size: 12px; font-weight: 700; flex-shrink: 0; white-space: nowrap;
}

/* ─── Count Chips ─────────────────────────────────────────────────── */
.count-row { display: flex; gap: 8px; margin: 10px 0 18px; }
.count-chip {
    font-size: 11.5px; color: var(--text-lo);
    background: var(--bg-sunken); border: 1px solid var(--border-soft);
    padding: 4px 12px; border-radius: 20px;
}

/* ─── Metrics Row ─────────────────────────────────────────────────── */
.metrics-row { display: flex; gap: 12px; margin-bottom: 20px; }

.metric-card {
    flex: 1; background: var(--bg-raised);
    border: 1px solid var(--border); border-radius: var(--radius-md);
    padding: 20px 16px; text-align: center; position: relative; overflow: hidden;
}

.metric-card::after {
    content: ''; position: absolute;
    top: 0; left: 20%; right: 20%; height: 1px;
}

.mc-gold::after   { background: linear-gradient(90deg, transparent, var(--gold), transparent); }
.mc-blue::after   { background: linear-gradient(90deg, transparent, #6366f1, transparent); }
.mc-green::after  { background: linear-gradient(90deg, transparent, var(--green), transparent); }
.mc-purple::after { background: linear-gradient(90deg, transparent, var(--purple), transparent); }

.metric-val { font-family: 'Cinzel', serif; font-size: 30px; font-weight: 700; color: var(--text-hi); line-height: 1; margin-bottom: 6px; }
.metric-lbl { font-size: 10.5px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--text-lo); }

/* ─── Progress Bar ────────────────────────────────────────────────── */
.prog-wrap {
    background: var(--bg-sunken); border-radius: 100px; height: 5px;
    margin-bottom: 24px; overflow: hidden; border: 1px solid var(--border-soft);
}

.prog-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--gold-dim), var(--gold), #f0d060);
    border-radius: 100px; transition: width .8s cubic-bezier(.4,0,.2,1);
}

/* ─── Criterion Cards ─────────────────────────────────────────────── */
.crit-card {
    background: var(--bg-sunken); border: 1px solid var(--border-soft);
    border-left: 3px solid var(--border); border-radius: var(--radius-sm);
    padding: 14px 16px; margin-bottom: 10px;
}

.crit-good    { border-left-color: var(--green); }
.crit-partial { border-left-color: var(--yellow); }
.crit-poor    { border-left-color: var(--red); }

.crit-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.crit-name { font-size: 13.5px; font-weight: 500; color: var(--text-hi); }
.crit-score { font-size: 12px; font-weight: 600; padding: 3px 10px; border-radius: 6px; border: 1px solid transparent; }

.cs-good    { background: rgba(62,207,142,.1);  color: var(--green);  border-color: rgba(62,207,142,.22); }
.cs-partial { background: rgba(245,197,66,.1);  color: var(--yellow); border-color: rgba(245,197,66,.22); }
.cs-poor    { background: rgba(248,113,113,.1); color: var(--red);    border-color: rgba(248,113,113,.22); }

.crit-evidence { font-size: 12.5px; color: var(--text-lo); line-height: 1.55; }

/* ─── Feedback Box ────────────────────────────────────────────────── */
.fb-label { font-size: 10.5px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 8px; }

.fb-box {
    background: var(--bg-sunken); border: 1px solid var(--border-soft);
    border-radius: var(--radius-sm); padding: 16px;
    font-size: 13px; color: var(--text-md); line-height: 1.7;
}

.fb-gold   { border-left: 3px solid rgba(212,168,42,.5); }
.fb-green  { border-left: 3px solid rgba(62,207,142,.4); }
.fb-yellow { border-left: 3px solid rgba(245,197,66,.4); }

/* ─── Entity Pills ────────────────────────────────────────────────── */
.entity-pill {
    display: inline-flex; align-items: center;
    background: rgba(212,168,42,.07); color: var(--gold);
    border: 1px solid rgba(212,168,42,.2); border-radius: 20px;
    padding: 4px 12px; margin: 4px;
    font-size: 12px; font-weight: 500;
}

/* ─── Source Rows ─────────────────────────────────────────────────── */
.source-row {
    display: flex; align-items: flex-start; gap: 10px;
    padding: 12px 14px; background: var(--bg-sunken);
    border: 1px solid var(--border-soft); border-radius: var(--radius-sm);
    margin-bottom: 7px; font-size: 13px; color: var(--text-md); line-height: 1.5;
}

.src-num {
    width: 22px; height: 22px; flex-shrink: 0;
    background: rgba(212,168,42,.1); color: var(--gold);
    border-radius: 6px; display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 700;
}

/* ─── Footer ──────────────────────────────────────────────────────── */
.footer {
    text-align: center; font-size: 11.5px; color: var(--text-xlo);
    padding: 20px 0 6px; margin-top: 20px;
    border-top: 1px solid var(--border-soft); letter-spacing: 0.06em;
}

/* ══ Streamlit Widget Overrides ══════════════════════════════════════ */

[data-testid="stSelectbox"] > div > div {
    background: var(--bg-sunken) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-hi) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}

[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 3px var(--gold-glow) !important;
}

.stTextArea textarea {
    background: var(--bg-sunken) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-hi) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important; line-height: 1.7 !important;
    resize: vertical !important;
    transition: border-color .2s, box-shadow .2s !important;
}

.stTextArea textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 3px var(--gold-glow) !important; outline: none !important;
}

.stTextArea textarea::placeholder { color: var(--text-xlo) !important; }

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, var(--gold-dim), var(--gold)) !important;
    color: #0a0a0f !important; border: none !important;
    border-radius: var(--radius-sm) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 700 !important; font-size: 14px !important; letter-spacing: 0.02em !important;
    padding: 10px 20px !important;
    box-shadow: 0 2px 12px var(--gold-glow) !important;
    transition: all .2s !important;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, var(--gold), #f0d060) !important;
    box-shadow: 0 4px 24px rgba(212,168,42,.3) !important;
    transform: translateY(-1px) !important;
}

.stButton > button[kind="secondary"] {
    background: var(--bg-sunken) !important; color: var(--text-lo) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important; font-size: 14px !important; transition: all .2s !important;
}

.stButton > button[kind="secondary"]:hover {
    border-color: var(--text-lo) !important;
    color: var(--text-md) !important; background: var(--bg-hover) !important;
}

.stExpander {
    background: var(--bg-sunken) !important;
    border: 1px solid var(--border-soft) !important;
    border-radius: var(--radius-sm) !important; overflow: hidden !important;
}

.stExpander summary {
    color: var(--text-lo) !important; font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important; font-weight: 500 !important;
    padding: 10px 14px !important; background: var(--bg-sunken) !important;
}

[data-testid="stTabs"] [role="tablist"] {
    background: var(--bg-sunken) !important;
    border: 1px solid var(--border-soft) !important;
    border-radius: var(--radius-sm) !important;
    padding: 4px !important; gap: 2px !important; margin-bottom: 18px !important;
}

[data-testid="stTabs"] button[role="tab"] {
    background: transparent !important; color: var(--text-lo) !important;
    border: none !important; border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important; font-weight: 500 !important;
    padding: 7px 16px !important; transition: all .15s !important;
}

[data-testid="stTabs"] button[role="tab"]:hover {
    color: var(--text-md) !important; background: var(--bg-hover) !important;
}

[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    background: var(--bg-raised) !important; color: var(--gold) !important;
    border: 1px solid var(--border) !important; font-weight: 600 !important;
}

.stSuccess { background: rgba(62,207,142,.07)  !important; border: 1px solid rgba(62,207,142,.2)  !important; color: #5ddfaa !important; border-radius: var(--radius-sm) !important; }
.stError   { background: rgba(248,113,113,.07) !important; border: 1px solid rgba(248,113,113,.2) !important; color: #f87171 !important; border-radius: var(--radius-sm) !important; }
.stWarning { background: rgba(245,197,66,.07)  !important; border: 1px solid rgba(245,197,66,.2)  !important; color: #e8b93e !important; border-radius: var(--radius-sm) !important; }
.stInfo    { background: rgba(155,140,255,.07) !important; border: 1px solid rgba(155,140,255,.2) !important; color: #a89ef7 !important; border-radius: var(--radius-sm) !important; }

.stSpinner > div { border-top-color: var(--gold) !important; }

::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: var(--bg-sunken); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-lo); }
</style>
""",
        unsafe_allow_html=True,
    )


def _sb_chip(text: str, kind: str, dot_cls: str) -> None:
    st.markdown(
        f'<div class="sb-chip sb-chip-{kind}"><div class="sb-dot {dot_cls}"></div>{text}</div>',
        unsafe_allow_html=True,
    )


_inject_styles()

if "student_answer" not in st.session_state:
    st.session_state.student_answer = ""
if "last_result" not in st.session_state:
    st.session_state.last_result = None

ollama_running = check_ollama_running()
model_ready = check_model_available(DEFAULT_OLLAMA_MODEL) if ollama_running else False

# ── Sidebar ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<div class="sb-brand">'
        '<div class="sb-icon">🏛️</div>'
        '<div><div class="sb-name">Sinhala Scorer</div>'
        '<div class="sb-sub">Anuradhapura Period</div></div>'
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-section">System Health</div>', unsafe_allow_html=True)

    if ollama_running:
        _sb_chip("OLLAMA Running", "ok", "dot-green")
    else:
        _sb_chip("OLLAMA Not Running", "err", "dot-red")

    if model_ready:
        _sb_chip(f"Model: {DEFAULT_OLLAMA_MODEL}", "ok", "dot-green")
    elif ollama_running:
        _sb_chip(f"Pull: {DEFAULT_OLLAMA_MODEL}", "warn", "dot-yellow")
    else:
        _sb_chip(f"Model: {DEFAULT_OLLAMA_MODEL}", "warn", "dot-yellow")

    st.markdown('<div class="sb-section" style="margin-top:20px">Pipeline</div>', unsafe_allow_html=True)

    for key, val in [
        ("RAG", "ChromaDB"),
        ("Ontology", "OWL"),
        ("LLM", f"OLLAMA ({DEFAULT_OLLAMA_MODEL})"),
        ("Mode", "Fully Offline"),
    ]:
        st.markdown(
            f'<div class="sb-stack-row">'
            f'<span class="sb-stack-key">{key}</span>'
            f'<span class="sb-stack-val">{val}</span>'
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="sb-section" style="margin-top:24px;font-size:9px">'
        "NLP Individual Assignment II · Option 1</div>",
        unsafe_allow_html=True,
    )


# ── Hero ──────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="hero">
    <div class="hero-eyebrow">⚡ AI-Powered Semantic Grader</div>
    <div class="hero-title">සිංහල ඉතිහාස පිළිතුරු ලකුණු දෙන්නා</div>
    <div class="hero-sub">Anuradhapura Period · Semantic scoring with RAG retrieval, OWL ontology verification, and contextual feedback.</div>
</div>
""",
    unsafe_allow_html=True,
)

# ── Status Bar ────────────────────────────────────────────────────────
ok_cls, ok_dot, ok_txt = ("sp-ok", "dot-green", "OLLAMA Connected") if ollama_running else ("sp-warn", "dot-yellow", "Start: ollama serve")
ml_cls, ml_dot, ml_txt = ("sp-ok", "dot-green", f"Model Ready · {DEFAULT_OLLAMA_MODEL}") if model_ready else ("sp-warn", "dot-yellow", f"Run: ollama pull {DEFAULT_OLLAMA_MODEL}")

st.markdown(
    f"""
<div class="status-bar">
    <div class="status-pill {ok_cls}"><div class="sb-dot {ok_dot}"></div>{ok_txt}</div>
    <div class="status-pill {ml_cls}"><div class="sb-dot {ml_dot}"></div>{ml_txt}</div>
    <div class="status-pill sp-info">
        <div class="sb-dot" style="background:var(--purple);box-shadow:0 0 6px var(--purple)"></div>
        Marks awarded for factual meaning, not word matching
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# ── Main Columns ──────────────────────────────────────────────────────
left_col, right_col = st.columns([1, 1.2], gap="large")

with left_col:
    st.markdown(
        '<div class="panel">'
        '<div class="panel-header">'
        '<div class="panel-step-badge">1</div>'
        '<div><div class="panel-title">ප්‍රශ්නය තෝරන්න</div>'
        '<div class="panel-title-sub">Select a Question</div></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )

    q_options = {qid: f"{qid}: {QUESTIONS[qid]['topic']}" for qid in QUESTIONS}
    selected_label = st.selectbox(
        "Question", options=list(q_options.values()), label_visibility="collapsed"
    )
    selected_qid = selected_label.split(":")[0].strip()
    question = get_question(selected_qid)

    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="panel-header">'
        '<div class="panel-step-badge">2</div>'
        '<div><div class="panel-title">ප්‍රශ්නය</div>'
        '<div class="panel-title-sub">Question</div></div>'
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="q-block">'
        f'<div class="q-sinhala">{question["sinhala"]}</div>'
        f'<div class="q-english">{question["english"]}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )

    with st.expander("📋 Marking Guide", expanded=False):
        for item in question["marking_guide"]:
            st.markdown(
                f'<div class="guide-row">'
                f'<div><div class="guide-name">{item["criterion"]}</div>'
                f'<div class="guide-desc">{item["description"]}</div></div>'
                f'<div class="guide-pts">{item["max_marks"]} pts</div>'
                f"</div>",
                unsafe_allow_html=True,
            )

with right_col:
    st.markdown(
        '<div class="panel">'
        '<div class="panel-header">'
        '<div class="panel-step-badge">3</div>'
        '<div><div class="panel-title">පිළිතුර ලියන්න</div>'
        '<div class="panel-title-sub">Write Your Answer in Sinhala</div></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )

    st.session_state.student_answer = st.text_area(
        "Student Answer",
        value=st.session_state.student_answer,
        placeholder="ඔබේ සිංහල පිළිතුර මෙතනට ලියන්න...",
        height=248,
        label_visibility="collapsed",
    )

    answer_text = st.session_state.student_answer.strip()
    word_count = len(answer_text.split()) if answer_text else 0
    char_count = len(answer_text)

    st.markdown(
        f'<div class="count-row">'
        f'<span class="count-chip">📝 {word_count} words</span>'
        f'<span class="count-chip">📄 {char_count} chars</span>'
        f"</div>",
        unsafe_allow_html=True,
    )

    b1, b2, _ = st.columns([1.3, 1, 1.2])
    with b1:
        score_btn = st.button("🎯 Score Answer", type="primary", use_container_width=True)
    with b2:
        clear_btn = st.button("Clear", type="secondary", use_container_width=True)

    if clear_btn:
        st.session_state.student_answer = ""
        st.session_state.last_result = None
        st.rerun()


# ── Scoring ───────────────────────────────────────────────────────────
if score_btn:
    if not st.session_state.student_answer.strip():
        st.error("⚠️ Please enter an answer before scoring.")
    elif not ollama_running:
        st.error("⚠️ OLLAMA is not running. Start it with: ollama serve")
    else:
        with st.spinner("Evaluating semantic correctness and historical evidence…"):
            orchestrator = OrchestratorAgent()
            st.session_state.last_result = orchestrator.run(
                selected_qid, st.session_state.student_answer
            )

result = st.session_state.last_result

if result:
    if result.get("error") and not result.get("criteria"):
        st.error(f"❌ Scoring failed: {result['error']}")
    else:
        st.markdown(
            "<div style='height:8px'></div>"
            "<div style='font-family:Cinzel,serif;font-size:18px;color:#f0eadc;"
            "letter-spacing:.06em;padding:16px 0 16px;"
            "border-top:1px solid #252840;margin-top:8px'>📊 Scoring Report</div>",
            unsafe_allow_html=True,
        )

        total      = result.get("total", 0)
        percentage = result.get("percentage", 0)
        grade      = result.get("grade", "-")
        entities   = result.get("entity_names", [])

        st.markdown(
            f"""
<div class="metrics-row">
    <div class="metric-card mc-gold">
        <div class="metric-val">{total}</div>
        <div class="metric-lbl">Score / 20</div>
    </div>
    <div class="metric-card mc-blue">
        <div class="metric-val">{percentage}%</div>
        <div class="metric-lbl">Percentage</div>
    </div>
    <div class="metric-card mc-green">
        <div class="metric-val">{grade}</div>
        <div class="metric-lbl">Grade</div>
    </div>
    <div class="metric-card mc-purple">
        <div class="metric-val">{len(entities)}</div>
        <div class="metric-lbl">Entities</div>
    </div>
</div>
<div class="prog-wrap">
    <div class="prog-fill" style="width:{min(max(total / 20, 0.0), 1.0) * 100:.1f}%"></div>
</div>
""",
            unsafe_allow_html=True,
        )

        tab1, tab2, tab3, tab4 = st.tabs(["සමස්ත ප්‍රතිඵලය", "ඇගයුම් නිර්ණායක", "ප්‍රතිපෝෂණය", "මූලාශ්‍ර"])

        with tab1:
            st.markdown('<div class="fb-label" style="color:var(--text-lo)">සමස්ත ප්‍රතිපෝෂණය (Overall Comment)</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="fb-box fb-gold">{result.get("overall_comment", "ප්‍රතිපෝෂණයක් නොමැත.")}</div>',
                unsafe_allow_html=True,
            )

            onto = result.get("ontology_note", "")
            if onto:
                st.markdown('<div class="fb-label" style="color:var(--text-lo);margin-top:16px">ඔන්ටොලොජි තහවුරු කිරීම (Ontology Verification)</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="fb-box fb-gold">{onto}</div>', unsafe_allow_html=True)

            if entities:
                st.markdown('<div class="fb-label" style="color:var(--text-lo);margin-top:16px">හඳුනාගත් ඓතිහාසික ස්ථාන සහ පුද්ගලයින්</div>', unsafe_allow_html=True)
                st.markdown(
                    "".join(f'<span class="entity-pill">{e}</span>' for e in entities[:12]),
                    unsafe_allow_html=True,
                )

        with tab2:
            for c in result.get("criteria", []):
                badge = c.get("badge", "poor")
                st.markdown(
                    f'<div class="crit-card crit-{badge}">'
                    f'<div class="crit-row">'
                    f'<div class="crit-name">{c.get("criterion", "නිර්ණායකය")}</div>'
                    f'<div class="crit-score cs-{badge}">{c.get("awarded", 0)}/{c.get("max", 4)} · {c.get("percentage", 0)}%</div>'
                    f"</div>"
                    f'<div class="crit-evidence">📎 {c.get("evidence", "සාක්ෂි සපයා නොමැත")}</div>'
                    f"</div>",
                    unsafe_allow_html=True,
                )

        with tab3:
            ca, cb = st.columns(2)
            with ca:
                st.markdown('<div class="fb-label" style="color:var(--green)">💪 ශක්තිමත් කරුණු (Strengths)</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="fb-box fb-green">{result.get("strengths", "හඳුනාගෙන නොමැත.")}</div>', unsafe_allow_html=True)
            with cb:
                st.markdown('<div class="fb-label" style="color:var(--yellow)">📈 වර්ධනය කරගත යුතු අංශ (Areas to Improve)</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="fb-box fb-yellow">{result.get("improvements", "හඳුනාගෙන නොමැත.")}</div>', unsafe_allow_html=True)

        with tab4:
            st.markdown('<div class="fb-label" style="color:var(--text-lo)">උපුටාගත් දැනුම් මූලාශ්‍ර (Retrieved Sources)</div>', unsafe_allow_html=True)
            sources = result.get("rag_sources", [])
            if sources:
                for i, s in enumerate(sources, 1):
                    st.markdown(
                        f'<div class="source-row"><div class="src-num">{i}</div>{s}</div>',
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    '<div style="font-size:13px;color:var(--text-lo);padding:12px 0">'
                    "මෙම පිළිතුර සඳහා මූලාශ්‍ර කිසිවක් හමු නොවීය.</div>",
                    unsafe_allow_html=True,
                )

st.markdown(
    '<div class="footer">🔒 Offline Pipeline · OLLAMA · ChromaDB · OWL Ontology · Semantic Evidence-Based Grading</div>',
    unsafe_allow_html=True,
)