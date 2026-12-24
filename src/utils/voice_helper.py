import io
import streamlit as st

LANG_MAP = {
    "en": "en",
    "te": "te",
    "hi": "hi",
    "kn": "kn",
    "ta": "ta",
}

LISTEN_LABELS = {
    "en": "🔊 Listen to this page",
    "te": "🔊 ఈ పేజీని వినండి",
    "hi": "🔊 इस पेज को सुनें",
    "kn": "🔊 ಈ ಪುಟವನ್ನು ಕೇಳಿ",
    "ta": "🔊 இந்தப் பக்கத்தைக் கேளுங்கள்",
}

PLAY_HINT = {
    "en": "Press play to hear full guidance in your language.",
    "te": "మీ భాషలో పూర్తి మార్గదర్శకత్వం వినడానికి ప్లే నొక్కండి.",
    "hi": "अपनी भाषा में पूरी जानकारी सुनने के लिए प्ले दबाएँ।",
    "kn": "ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಪೂರ್ಣ ಮಾರ್ಗದರ್ಶನ ಕೇಳಲು ಪ್ಲೇ ಒತ್ತಿರಿ.",
    "ta": "உங்கள் மொழியில் முழு வழிகாட்டுதலைக் கேட்க பிளே அழுத்தவும்.",
}


@st.cache_data(show_spinner=False)
def text_to_speech_bytes(text: str, lang_code: str = "en") -> bytes:
    if not text or not text.strip():
        return b""

    try:
        from gtts import gTTS

        tts = gTTS(
            text=text.strip(),
            lang=LANG_MAP.get(lang_code, "en")
        )

        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)

        return fp.read()

    except Exception as e:
        print(f"Voice generation error: {e}")
        return b""


def render_page_voice_guide(
    text: str,
    lang_code: str = "en",
    key_prefix: str = "page"
):
    label = LISTEN_LABELS.get(
        lang_code, LISTEN_LABELS["en"]
    )

    state_key = f"voice_play_{key_prefix}_{lang_code}"

    with st.container(border=True):

        c1, c2 = st.columns([2.2, 3])

        with c1:
            if st.button(
                label,
                key=f"btn_{state_key}",
                use_container_width=True
            ):
                st.session_state[state_key] = True

        with c2:
            if st.session_state.get(state_key, False):

                audio_bytes = text_to_speech_bytes(
                    text,
                    lang_code=lang_code
                )

                if audio_bytes:
                    st.audio(audio_bytes, format="audio/mp3")
                else:
                    st.warning(
                        "Voice audio unavailable. "
                        "Please check the internet connection."
                    )

            else:
<<<<<<< HEAD
                st.caption(PLAY_HINT.get(lang_code, PLAY_HINT["en"]))
                
=======
                st.caption(
                    PLAY_HINT.get(lang_code, PLAY_HINT["en"])
                )
>>>>>>> 3600b77 (previous and future statistics)
