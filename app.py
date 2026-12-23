from pathlib import Path

import streamlit as st
from PIL import Image

MODEL_PATH = Path("models/road_damage_best.pt")

st.set_page_config(page_title="RoadSense AI", page_icon="🛣️", layout="centered")
st.title("🛣️ RoadSense AI")
st.caption("Multimodal road damage detection and multilingual complaint intelligence")
st.info(
    "Academic prototype. Predictions are decision-support signals only; "
    "a human reviewer must verify every report."
)

uploaded = st.file_uploader("Upload a road image", type=["jpg", "jpeg", "png"])
complaint = st.text_area("Complaint description", placeholder="Describe the road issue...")
language = st.selectbox("Complaint language", ["English", "Hindi", "Marathi", "Other"])

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Uploaded road image", use_container_width=True)

if st.button("Analyse report", type="primary"):
    if uploaded is None and not complaint.strip():
        st.warning("Upload an image or enter a complaint first.")
    else:
        st.warning(
            "The trained RoadSense models are not yet configured. "
            "Complete dataset preparation and training, then place the verified "
            "detector checkpoint at models/road_damage_best.pt."
        )
        st.write("Selected language:", language)
        if complaint.strip():
            st.write("Complaint received for the future NLP pipeline.")
        if uploaded:
            st.write("Image received for the future vision pipeline.")

st.divider()
st.caption("No external inference API is called by this demonstration scaffold.")
