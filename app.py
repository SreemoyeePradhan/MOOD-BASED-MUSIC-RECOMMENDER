# app.py
import streamlit as st
import numpy as np
from PIL import Image
from fer import FER
import random
from utils import EMOTION_TO_MOOD, search_youtube_songs

st.set_page_config(page_title="MoodMusic — Face-based Song Recommender", page_icon="🎧")
st.title("🎵 MoodMusic — Recommend songs based on your face")
st.markdown("Look at your camera and get song suggestions automatically!")

# Initialize FER detector (image-only)
detector = FER(mtcnn=True)

# Streamlit camera input
st.info("Click below to take a selfie:")
img_file_buffer = st.camera_input("Capture your face")

if img_file_buffer is not None:
    # Convert to RGB PIL image
    image = Image.open(img_file_buffer).convert("RGB")
    st.image(image, caption="Captured Image", use_column_width=True)
    
    # Convert to numpy array
    img_array = np.array(image)
    
    st.info("Analyzing your mood...")
    try:
        # Detect emotions in the image
        emotions = detector.detect_emotions(img_array)
        
        if emotions:
            # Pick the first detected face and find dominant emotion
            dominant_emotion = max(emotions[0]["emotions"], key=emotions[0]["emotions"].get)
        else:
            dominant_emotion = "neutral"
        
        # Map detected emotion to mood
        mood = EMOTION_TO_MOOD.get(dominant_emotion, "calm")
        st.success(f"Detected mood: **{mood.upper()}**")
        st.write("Recommended songs for you:")

        # Fetch dynamic songs from YouTube API
        songs = search_youtube_songs(mood, max_results=3)
        for s in songs:
            st.markdown(f"[{s}]({s})")
            
    except Exception as e:
        st.error("Could not detect a face. Try again with good lighting and a clear frontal face.")
        st.write("Debug info:", str(e))

st.write("---")
st.markdown(
    """
**Notes:**
- This prototype uses the FER library for facial emotion recognition (image-only).
- Songs are dynamically fetched from YouTube based on your detected mood.
- Accuracy depends on lighting, camera angle, and expression intensity.
"""
)
