
import streamlit as st
from config import settings

st.set_page_config(
    page_title="AI Movie Dubbing",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Dubbing Studio")
st.write("Translate and dub videos using AI.")

st.divider()

st.subheader("1. Upload Your Video")

video = st.file_uploader(
    "Choose a video",
    type=["mp4", "mov", "mkv"]
)

st.subheader("2. Select Language")

target_language = st.selectbox(
    "Dubbing Language",
    ["Hindi", "English", "Spanish", "French",
     "German", "Japanese", "Korean"]
)

st.subheader("3. Select AI Voice")

voice = st.selectbox(
    "Choose Voice",
    settings.voices
)

st.divider()

if st.button("🎙️ Start Movie Dubbing"):
    if not video:
        st.error("Please upload a video first.")
    elif not settings.api_keys:
        st.error("Please configure your Gemini API key.")
    else:
        st.info(
            "Upload successful. The dubbing engine "
            "will be connected in the next development step."
        )

st.caption("AI Movie Dubbing Studio | Version 1.0")
