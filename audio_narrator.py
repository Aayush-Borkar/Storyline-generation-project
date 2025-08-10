from gtts import gTTS
import os
from datetime import datetime

# Supported languages
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Tamil": "ta",
    "Marathi": "mr",
    "Gujarati": "gu"
}

# Function to return list of supported languages
def get_supported_languages():
    return list(LANGUAGES.keys())

# Function to convert story to audio in selected language
def convert_story_to_audio(story_text, language="English"):
    lang_code = LANGUAGES.get(language, "en")  # fallback to English
    tts = gTTS(text=story_text, lang=lang_code)
    
    os.makedirs("stories", exist_ok=True)
    filename = f"stories/story_{datetime.now().strftime('%Y%m%d%H%M%S')}.mp3"
    
    tts.save(filename)
    return filename
