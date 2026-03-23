from gtts import gTTS
import uuid
import os
os.makedirs("downloads", exist_ok=True)

def text_to_audio(text):
    os.makedirs("static", exist_ok=True)
    filename = f"static/audio_{uuid.uuid4().hex}.mp3"

    try:
        tts = gTTS(text[:500])
        tts.save(filename)
        return filename
    except:
        return None  # Prevent crash if gTTS fails
