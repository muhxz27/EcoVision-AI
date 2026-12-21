
import streamlit as st
import sys
from pathlib import Path
from PIL import Image
from datetime import datetime

if "prediction_history" not in st.session_state:
    st.session_state["prediction_history"] = []

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.predict import predict_image

st.set_page_config(
    page_title="EcoVision | Smart Waste AI",
    page_icon="🌿",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #183c2b 0%, transparent 38%),
        radial-gradient(ellipse at 95% 30%, #142c21 0%, transparent 35%),
        #09130e;
    color: #edf7ef;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    font-family: 'Outfit', sans-serif !important;
    color: #f0fff3 !important;
}

.brand {
    color: #a6f26b;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero {
    padding: 35px 0 28px 0;
}

.hero h1 {
    font-size: clamp(42px, 6vw, 68px);
    line-height: 1.08;
    margin: 12px 0;
    font-weight: 800;
}

.hero h1 span {
    color: #a6f26b;
}

.hero p {
    color: #a3b8a8;
    font-size: 17px;
    max-width: 600px;
    line-height: 1.7;
}

.pill {
    display: inline-block;
    padding: 8px 14px;
    border-radius: 30px;
    background: #193c29;
    color: #b7f48b;
    border: 1px solid #376744;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.panel {
    background: linear-gradient(145deg, #172a20, #101e17);
    border: 1px solid #294634;
    border-radius: 20px;
    padding: 24px;
}

.panel-title {
    color: #f0fff3;
    font-family: 'Outfit', sans-serif;
    font-size: 22px;
    font-weight: 700;
}

.muted {
    color: #9bb0a0;
    font-size: 14px;
}

.result-name {
    color: #b4f57b;
    font-family: 'Outfit', sans-serif;
    font-size: 38px;
    font-weight: 800;
    margin-top: 8px;
}

.big-number {
    color: #b4f57b;
    font-family: 'Outfit', sans-serif;
    font-size: 38px;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(110deg, #a5ef69, #62c978);
    color: #102016;
    border: none;
    border-radius: 12px;
    font-weight: 800;
    min-height: 48px;
    transition: all .2s ease;
}

.stButton > button:hover {
    background: #c0ff8a;
    color: #102016;
    border: none;
    transform: translateY(-2px);
}

[data-testid="stFileUploaderDropzone"] {
    background: #14271b;
    border: 1.5px dashed #659b61;
    border-radius: 16px;
}

[data-testid="stFileUploaderDropzone"]:hover {
    border-color: #b4f57b;
    background: #193321;
}

[data-testid="stMetric"] {
    background: #193024;
    border: 1px solid #345b3e;
    padding: 16px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #b4f57b;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #55bd75, #b4f57b);
}

hr {
    border-color: #294333;
}

#MainMenu, footer {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <div class="brand">🌿 ECOVISION TECHNOLOGIES</div>
    <div style="margin-top:18px;">
        <span class="pill">✦ AI-POWERED WASTE INTELLIGENCE</span>
    </div>
    <h1>Give waste a <span>second life.</span></h1>
    <p>
        Smarter waste identification starts here.
        Upload an image, let AI analyze it, and discover
        which category your waste belongs to.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- CATEGORY STRIP ----------
st.markdown("""
<div class="panel" style="padding:17px 22px;">
    <div style="color:#a6f26b;font-weight:700;
    font-size:12px;letter-spacing:2px;margin-bottom:12px;">
        SIX WASTE CATEGORIES
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:12px;">
        <span class="pill">📦 CARDBOARD</span>
        <span class="pill">🍾 GLASS</span>
        <span class="pill">🥫 METAL</span>
        <span class="pill">📄 PAPER</span>
        <span class="pill">🧴 PLASTIC</span>
        <span class="pill">🗑️ TRASH</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------- MAIN WORKSPACE ----------
left, right = st.columns([0.95, 1.05], gap="large")

with left:
    st.markdown("""
    <div class="panel">
        <div class="panel-title">📤 Image laboratory</div>
        <p class="muted">
            Upload a waste image for instant AI classification.
        </p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Drop your image here",
        type=["jpg", "jpeg", "png"],
        key="waste_upload"
    )

    if uploaded_file:
        try:
            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Image ready for analysis",
                use_container_width=True
            )

            if st.button(
                    "♻️ Analyze my image",
                    type="primary",
                    use_container_width=True
            ):
                with st.spinner("Analyzing..."):
                    result = predict_image(image)

                st.session_state["prediction_result"] = result
                st.session_state["prediction_file"] = uploaded_file.name

                st.rerun()

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.markdown("""
        <div class="panel" style="text-align:center;padding:35px 15px;">
            <div style="font-size:48px;">🌱</div>
            <div style="color:#b4f57b;font-size:19px;
            font-weight:700;margin-top:12px;">
                Ready when you are
            </div>
            <p class="muted">
                Your next image could be the start of
                something sustainable.
            </p>
        </div>
        """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="panel">
        <div class="panel-title">✨ AI analysis</div>
        <p class="muted">
            Your classification results will appear here.
        </p>
    </div>
    """, unsafe_allow_html=True)

    result = st.session_state.get("prediction_result")
    current_file = uploaded_file.name if uploaded_file else None
    previous_file = st.session_state.get("prediction_file")

    if result and current_file == previous_file:
        category = result["class"].title()
        confidence = result["confidence"] * 100

        if result["class"] == "unknown":

            st.markdown(f"""
            <div class="panel" style="margin-top:15px;">
                <div class="muted">⚠️ UNCERTAIN CLASSIFICATION</div>
                <div class="result-name">🔍 Unknown Object</div>
                <div class="muted" style="margin-top:8px;">
                    This image may not contain a recognizable waste item,
                    or the model is not confident enough.
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.warning(
                "Please upload a clearer image of cardboard, glass, "
                "metal, paper, plastic or trash."
            )

        else:

            st.markdown(f"""
            <div class="panel" style="margin-top:15px;">
                <div class="muted">IDENTIFIED WASTE CATEGORY</div>
                <div class="result-name">🌿 {category}</div>
                <div class="muted" style="margin-top:8px;">
                    Classification successfully completed.
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")

        a, b = st.columns(2)
        a.metric("Model confidence", f"{confidence:.2f}%")
        b.metric("Categories analyzed", "06")

        st.markdown("### 📊 Prediction breakdown")
        st.caption("Probability scores across all six categories")

        for name, score in result["all_predictions"].items():
            percentage = score * 100
            st.markdown(
                f"**{name.title()}** · {percentage:.2f}%"
            )
            st.progress(float(score))

        st.caption(
            "Model confidence is not a guarantee of correctness. "
            "Always check local recycling guidelines."
        )


    else:
        st.markdown("""
        <div class="panel" style="margin-top:15px;
        min-height:290px;display:flex;flex-direction:column;
        justify-content:center;text-align:center;">
            <div style="font-size:54px;">🔬</div>
            <div style="font-size:22px;font-weight:700;
            color:#b4f57b;margin-top:14px;">
                Awaiting your image
            </div>
            <p class="muted">
                Upload an image and click Analyze
                to reveal the AI prediction.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ---------- FOOTER ----------
st.write("")
st.divider()

st.markdown("""
<div style="text-align:center;padding:20px 0;">
    <div style="color:#b4f57b;font-size:20px;
    font-family:Outfit;font-weight:800;">
        🌿 EcoVision AI
    </div>
    <p style="color:#91a596;font-size:13px;">
        Built with Python · ONNX Runtime · Streamlit
    </p>
    <p style="color:#637a69;font-size:11px;">
        SEE THE WASTE. UNDERSTAND THE IMPACT.
    </p>
</div>
""", unsafe_allow_html=True)

# RECENT PREDICTIONS
st.divider()

st.markdown("## 🕘 Recent Predictions")

history = st.session_state["prediction_history"]

if history:
    for item in history:
        st.markdown(
            f"""
            **♻️ {item['category']}**
            - Confidence: {item['confidence']:.2f}%
            - Image: {item['filename']}
            - Time: {item['time']}
            """
        )
else:
    st.info("No predictions yet!")