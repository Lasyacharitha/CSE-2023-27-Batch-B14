# Optional Text-to-Speech helper (gTTS) for farmers with low literacy
from io import BytesIO
from gtts import gTTS


def text_to_speech_bytes(text: str, lang_code: str = "en"):
    """Converts advice text to MP3 audio bytes in the selected language."""
    try:
        tts = gTTS(text=text, lang=lang_code, slow=False)
        fp = BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp.read()
    except Exception:
        return None