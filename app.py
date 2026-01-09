import streamlit as st
import requests
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="DeepGuard AI",
    page_icon="🛡️",
    layout="centered"
)

# ---------------- CYBER / HACKER THEME CSS ----------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #020617, #000000 70%);
    color: #e5e7eb;
}

/* Neon Title */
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

/* Card */
.card {
    background: rgba(3, 7, 18, 0.78);
    border-radius: 18px;
    padding: 26px;
    margin-bottom: 30px;
    border: 1px solid rgba(0,255,170,0.3);
    box-shadow: 0 0 35px rgba(0,255,170,0.15);
}

/* Button */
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

/* Status text */
.status {
    color: #22d3ee;
    font-size: 14px;
}

/* Risk colors */
.low { color:#22c55e; font-weight:700; }
.medium { color:#facc15; font-weight:700; }
.high { color:#ef4444; font-weight:700; }

/* Scan overlay */
.scanline {
    position: fixed;
    inset: 0;
    background: repeating-linear-gradient(
        to bottom,
        rgba(255,255,255,0.03),
        rgba(255,255,255,0.03) 1px,
        transparent 1px,
        transparent 5px
    );
    pointer-events: none;
}
</style>

<div class="scanline"></div>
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
st.write("Upload **video or audio evidence** for AI-based authenticity analysis.")

uploaded_file = st.file_uploader(
    "Supported formats: MP4 (video), WAV (audio)",
    type=["mp4", "wav"]
)
st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ANALYSIS WITH PROGRESS ----------------
if uploaded_file:
    st.success("Media secured in analysis pipeline")

    if st.button("▶ START AI SCAN"):
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧠 Agentic AI Processing")

        progress = st.progress(0)
        status = st.empty()

        steps = [
            "Initializing secure sandbox...",
            "Extracting video & audio streams...",
            "Running Video Anomaly Detection Agent...",
            "Running Audio Authenticity Agent...",
            "Correlating multi-modal signals...",
            "Decision Agent evaluating risk level..."
        ]

        for i, step in enumerate(steps):
            status.markdown(f"<span class='status'>{step}</span>", unsafe_allow_html=True)
            time.sleep(0.7)
            progress.progress(int((i + 1) / len(steps) * 100))

        try:
            response = requests.post(
                "http://localhost:8000/analyze",
                files={"file": uploaded_file},
                timeout=60
            )

            if response.status_code == 200:
                data = response.json()

                video_score = data.get("video_score", 0)
                audio_score = data.get("audio_score", 0)
                risk = data.get("risk_level", "LOW")
                result = data.get("result", "")

                st.markdown("---")
                st.subheader("📡 Threat Intelligence Report")

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Video Anomaly Score (%)", video_score)
                with col2:
                    st.metric("Audio Anomaly Score (%)", audio_score)

                if risk == "LOW":
                    st.markdown(
                        "Risk Status: <span class='low'>LOW RISK</span>",
                        unsafe_allow_html=True
                    )
                elif risk == "MEDIUM":
                    st.markdown(
                        "Risk Status: <span class='medium'>MODERATE RISK</span>",
                        unsafe_allow_html=True
                    )
                elif risk == "HIGH":
                    st.markdown(
                        "Risk Status: <span class='high'>HIGH RISK</span>",
                        unsafe_allow_html=True
                    )

                st.write("")

                # Result message (correct Streamlit usage)
                if risk == "HIGH":
                    st.error("🚨 " + result)
                elif risk == "MEDIUM":
                    st.warning("⚠️ " + result)
                else:
                    st.success("✅ " + result)

                # Responsible AI note
                st.caption(
                    "ℹ️ Scores represent anomaly probability, not a final verdict. "
                    "Environmental factors such as lighting, motion blur, compression, "
                    "and background noise may influence results."
                )

            else:
                st.error("AI engine error during scan.")

        except Exception as e:
            st.error(f"Connection failure: {e}")

        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div style="text-align:center;color:#9ca3af;font-size:13px;margin-top:40px;">
🧠 Built by <b>Team Cortex OS</b> • DeepGuard AI<br>
Advanced Cyber Security Hackathon Prototype
</div>
""", unsafe_allow_html=True)
