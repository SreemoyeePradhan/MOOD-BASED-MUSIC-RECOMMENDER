# utils.py
import os
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# Mapping detected emotions to mood categories
EMOTION_TO_MOOD = {
    "happy": "happy",
    "sad": "sad",
    "neutral": "calm",
    "angry": "angry",
    "surprise": "surprised",
    "fear": "anxious",
    "disgust": "disgusted"
}

def search_youtube_songs(mood, max_results=3):
    """
    Search YouTube for music videos based on mood.
    Returns a list of YouTube video URLs.
    """
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    request = youtube.search().list(
        part="snippet",
        q=f"{mood} music",
        type="video",
        maxResults=max_results
    )
    response = request.execute()

    # Extract video URLs
    videos = [f"https://www.youtube.com/watch?v={item['id']['videoId']}" for item in response['items']]
    return videos
