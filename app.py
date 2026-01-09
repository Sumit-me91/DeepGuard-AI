import streamlit as st
import time
import tempfile
import os

# ---------------- IMPORT AI AGENTS ----------------
from agents.video_agent import analyze_video
from agents.audio_agent import analyze_audio
from agents.decision_agent import make_decision
from agents.response_agent import generate_response


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="DeepGuard AI",
    page_icon="🛡️",
    layout="centered"
)

# ---------------- CYBER THEME CSS ----------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #020617, #000000 70%);
    color: #e5e7eb;
}
.title {
    font-size: 44px;
    font-weight: 800;
    color: #00ffaa;
    text-shadow: 0 0 25px rgba(0,255,170,0.7);
}
.subtitle {
    color: #9ca3af;
    margin-bottom: 25px;
}
.card {
    background: rgba(3, 7, 18, 0.78);
    border-radius: 18px;
    padding: 26px;
    margin-bottom: 30px;
    border: 1px solid rgba(0,255,170,0.3);
    box-shadow: 0 0 35px rgba(0,255,170,0.15);
}
.stButton>button {
    background: linear-gradient(90deg, #00ffaa, #00d4ff);
    color: #020617;
    font-weight: 800;
    border-radius: 12px;
    padding: 10px 26px;
    border: none;
}
.stButton>button:hover {
    box-shadow: 0 0 25px rgba(0,255,255,0.8);
}
.low { color:#22c55e; font-weight:700; }
.medium { color:#facc15; font-weight:700; }
.high { color:#ef4444; font-weight:700; }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">DEEPGUARD AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Agentic Cyber-AI System for Deepfake Detection & Authenticity Analysis</div>',
    unsafe_allow_html=True
)

# ---------------- UPLOAD SECTION ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("🔐 Media Intake")
uploaded_file = st.file_uploader(
    "Upload video or audio evidence",
    type=["mp4", "wav"]
)
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PROCESSING ----------------
if uploaded_file:
    st.success("Media secured in analysis pipeline")

    if st.button("▶ START AI SCAN"):
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧠 Agentic AI Processing")

        progress = st.progress(0)
        status = st.empty()

        steps = [
            "Initializing secure sandbox...",
            "Extracting media streams...",
            "Running Video Anomaly Agent...",
            "Running Audio Authenticity Agent...",
            "Correlating multi-modal signals...",
            "Decision Agent evaluating risk..."
        ]

        for i, step in enumerate(steps):
            status.write(step)
            time.sleep(0.6)
            progress.progress(int((i + 1) / len(steps) * 100))

        # ---- SAVE FILE TEMPORARILY ----
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(uploaded_file.read())
            file_path = tmp.name

        # ---- RUN AI AGENTS DIRECTLY ----
        video_score = analyze_video(file_path)
        audio_score = analyze_audio(file_path)
        risk = make_decision(video_score, audio_score)
        result = generate_response(risk)

        # ---- CLEANUP ----
        os.remove(file_path)

        st.markdown("---")
        st.subheader("📡 Threat Intelligence Report")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Video Anomaly Score (%)", video_score)
        with col2:
            st.metric("Audio Anomaly Score (%)", audio_score)

        # ---------------- CONFIDENCE GAUGE ----------------
        overall_confidence = round((video_score * 0.6) + (audio_score * 0.4), 2)
        st.subheader("🎯 Overall Confidence Assessment")

        if overall_confidence <= 30:
            st.progress(overall_confidence / 100)
            st.success(f"🟢 LOW CONFIDENCE ({overall_confidence}%) – Appears authentic")
        elif overall_confidence <= 60:
            st.progress(overall_confidence / 100)
            st.warning(f"🟡 MEDIUM CONFIDENCE ({overall_confidence}%) – Manual review suggested")
        else:
            st.progress(overall_confidence / 100)
            st.error(f"🔴 HIGH CONFIDENCE ({overall_confidence}%) – Strong deepfake indicators")

        # ---------------- FINAL VERDICT ----------------
        if risk == "HIGH":
            st.error("🚨 " + result)
        elif risk == "MEDIUM":
            st.warning("⚠️ " + result)
        else:
            st.success("✅ " + result)

        st.caption(
            "ℹ️ Scores represent anomaly confidence, not a final or legal verdict. "
            "Environmental factors like lighting, compression, and noise may affect results."
        )

        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div style="text-align:center;color:#9ca3af;font-size:13px;margin-top:40px;">
🧠 Built by <b>Team Cortex OS</b> • DeepGuard AI<br>
Hackathon-ready | Agentic AI | Cyber Security
</div>
""", unsafe_allow_html=True)
