# app.py
"""
Main Streamlit application for the Offline Sinhala History Answer Scorer.
Topic: Anuradhapura Period - Ancient Sri Lanka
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

st.markdown(
    """
<style>
    .good-badge    { background:#d4edda; color:#155724; padding:4px 10px; border-radius:6px; font-weight:600; }
    .partial-badge { background:#fff3cd; color:#856404; padding:4px 10px; border-radius:6px; font-weight:600; }
    .poor-badge    { background:#f8d7da; color:#721c24; padding:4px 10px; border-radius:6px; font-weight:600; }
    .score-box     { background:#e8f4f8; border-radius:12px; padding:20px; text-align:center; }
    .entity-pill   { background:#e2e3f0; color:#3a3a6e; border-radius:20px; padding:3px 12px; margin:3px; display:inline-block; font-size:13px; }
</style>
""",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("🏛️ Sinhala Scorer")
    st.caption("Anuradhapura Period")
    st.divider()

    if check_ollama_running():
        st.success("✅ OLLAMA: Running")
        if check_model_available(DEFAULT_OLLAMA_MODEL):
            st.success(f"✅ Model: {DEFAULT_OLLAMA_MODEL}")
        else:
            st.warning(f"⚠️ Run: ollama pull {DEFAULT_OLLAMA_MODEL}")
    else:
        st.error("❌ OLLAMA not running\nRun: ollama serve")

    st.divider()
    st.markdown("**ක්රමය (System)**")
    st.markdown("- 🔍 RAG: ChromaDB")
    st.markdown("- 🌐 Ontology: OWL")
    st.markdown(f"- 🤖 LLM: OLLAMA ({DEFAULT_OLLAMA_MODEL})")
    st.markdown("- 🔒 Fully Offline")
    st.divider()
    st.caption("NLP Individual Assignment II\nOption 1: Anuradhapura Period")

st.title("🏛️ සිංහල ඉතිහාස පිළිතුරු ලකුණු දෙන්නා")
st.subheader("අනුරාධපුර යුගය - Anuradhapura Period")
st.info(
    "ශිෂ්‍යයාගේ සිංහල පිළිතුරු AI ක්රමය මගින් ලකුණු ගනී. | "
    "AI scores student Sinhala answers using RAG + Ontology + OLLAMA."
)

st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("1️⃣ ප්රශ්නය තෝරන්න")
    q_options = {qid: f"{qid}: {QUESTIONS[qid]['topic']}" for qid in QUESTIONS}
    selected_label = st.selectbox(
        "Question",
        options=list(q_options.values()),
        label_visibility="collapsed",
    )
    selected_qid = selected_label.split(":")[0].strip()

with col2:
    question = get_question(selected_qid)
    st.subheader("2️⃣ ප්රශ්නය")
    st.markdown(f"**{question['sinhala']}**")
    st.caption(f"*{question['english']}*")

    with st.expander("📋 Marking Guide බලන්න"):
        for item in question["marking_guide"]:
            st.markdown(
                f"- **{item['criterion']}** - {item['max_marks']} marks  \n"
                f"  _{item['description']}_"
            )

st.divider()

st.subheader("3️⃣ ඔබේ පිළිතුර ලියන්න (Write your answer in Sinhala)")
student_answer = st.text_area(
    "Student Answer",
    placeholder="ඔබේ සිංහල පිළිතුර මෙතනට ලියන්න...\nWrite your Sinhala answer here...",
    height=220,
    label_visibility="collapsed",
)

word_count = len(student_answer.split()) if student_answer.strip() else 0
st.caption(f"Word count: {word_count}")

col_btn1, col_btn2, _ = st.columns([1, 1, 4])
with col_btn1:
    score_btn = st.button("🎯 ලකුණු දෙන්න (Score)", type="primary", use_container_width=True)
with col_btn2:
    if st.button("🗑️ Clear", use_container_width=True):
        st.rerun()

if score_btn:
    if not student_answer.strip():
        st.warning("කරුණාකර පිළිතුරක් ලියන්න. | Please write an answer first.")
    elif not check_ollama_running():
        st.error("OLLAMA is not running. Please start it with: ollama serve")
    else:
        with st.spinner("ලකුණු ගණනය කරමින් පවතී... AI is analyzing your answer..."):
            orchestrator = OrchestratorAgent()
            result = orchestrator.run(selected_qid, student_answer)

        if result.get("error") and not result.get("criteria"):
            st.error(f"Error: {result['error']}")
        else:
            st.divider()
            st.subheader("📊 ලකුණු ප්රතිඵල - Scoring Results")

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                st.metric("මුළු ලකුණු | Total Score", f"{result['total']}/20")
            with c2:
                st.metric("ප්රතිශතය | Percentage", f"{result['percentage']}%")
            with c3:
                st.metric("ශ්රේණිය | Grade", result["grade"])
            with c4:
                entity_count = len(result.get("entity_names", []))
                st.metric("Ontology Entities", entity_count)

            st.progress(result["total"] / 20)

            st.divider()

            st.subheader("📋 නිර්ණායක අනුව ලකුණු - Criteria Breakdown")
            for criterion in result.get("criteria", []):
                badge_class = f"{criterion['badge']}-badge"
                with st.expander(
                    f"**{criterion['criterion']}** - "
                    f"{criterion['awarded']}/{criterion['max']} marks ({criterion['percentage']}%)"
                ):
                    badge_html = (
                        f'<span class="{badge_class}">{criterion["awarded"]}/{criterion["max"]} marks</span>'
                    )
                    st.markdown(badge_html, unsafe_allow_html=True)
                    st.markdown(f"**සාක්ෂිය | Evidence:** {criterion['evidence']}")
                    if criterion["badge"] == "good":
                        st.success("Full or near-full marks awarded.")
                    elif criterion["badge"] == "partial":
                        st.warning("Partial marks - some criteria not fully addressed.")
                    else:
                        st.error("Low marks - criterion not addressed adequately.")

            st.divider()

            col_a, col_b = st.columns(2)
            with col_a:
                st.subheader("💪 ශක්තීන් | Strengths")
                st.success(result.get("strengths", "No strengths noted."))
                st.subheader("📝 Overall Comment")
                st.info(result.get("overall_comment", ""))
            with col_b:
                st.subheader("📈 වැඩිදියුණු | Improvements")
                st.warning(result.get("improvements", "No improvements noted."))

                st.subheader("🌐 Ontology Verification")
                onto_note = result.get("ontology_note", "")
                if onto_note:
                    st.info(onto_note)
                    entity_html = " ".join(
                        f'<span class="entity-pill">{entity}</span>'
                        for entity in result.get("entity_names", [])[:8]
                    )
                    st.markdown(entity_html, unsafe_allow_html=True)
                else:
                    st.warning("No historical entities recognized by ontology.")

            with st.expander("🔍 RAG: Retrieved Knowledge Sources"):
                sources = result.get("rag_sources", [])
                if sources:
                    for source in sources:
                        st.markdown(f"- 📄 {source}")
                else:
                    st.write("No sources retrieved.")

st.divider()
st.caption(
    "🔒 Fully offline system | OLLAMA + ChromaDB + OWL Ontology + Streamlit | "
    "NLP Assignment II - Anuradhapura Period"
)
