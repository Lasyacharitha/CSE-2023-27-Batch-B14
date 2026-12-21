import json
import os
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE_FILE = os.path.join(BASE_DIR, "src", "i18n", "districts_cache.json")

SCRIPT_MAP = {
    "te": sanscript.TELUGU,
    "hi": sanscript.DEVANAGARI,
    "kn": sanscript.KANNADA,
    "ta": sanscript.TAMIL,
}

STATE_TRANSLATIONS = {
    "Andhra Pradesh": {"te": "ఆంధ్ర ప్రదేశ్", "hi": "आंध्र प्रदेश", "kn": "ಆಂಧ್ರ ಪ್ರದೇಶ", "ta": "ஆந்திரப் பிரதேசம்"},
    "Arunachal Pradesh": {"te": "అరుణాచల్ ప్రదేశ్", "hi": "अरुणाचल प्रदेश", "kn": "ಅರುಣಾಚಲ ಪ್ರದೇಶ", "ta": "அருணாச்சலப் பிரதேசம்"},
    "Assam": {"te": "అస్సాం", "hi": "असम", "kn": "ಅಸ್ಸಾಂ", "ta": "அசாம்"},
    "Bihar": {"te": "బీహార్", "hi": "बिहार", "kn": "ಬಿಹಾರ", "ta": "பீகார்"},
    "Chhattisgarh": {"te": "ఛత్తీస్‌గఢ్", "hi": "छत्तीसगढ़", "kn": "ಛತ್ತೀಸ್‌ಗಢ", "ta": "சத்தீஸ்கர்"},
    "Goa": {"te": "గోవా", "hi": "गोवा", "kn": "ಗೋವಾ", "ta": "கோவா"},
    "Gujarat": {"te": "గుజరాత్", "hi": "गुजरात", "kn": "ಗುಜರಾತ್", "ta": "குஜராத்"},
    "Haryana": {"te": "హర్యానా", "hi": "हरियाणा", "kn": "ಹರಿಯಾಣ", "ta": "ஹரியானா"},
    "Himachal Pradesh": {"te": "హిమాచల్ ప్రదేశ్", "hi": "हिमाचल प्रदेश", "kn": "ಹಿಮಾಚಲ ಪ್ರದೇಶ", "ta": "இமாச்சலப் பிரதேசம்"},
    "Jharkhand": {"te": "జార్ఖండ్", "hi": "झारखंड", "kn": "ಜಾರ್ಖಂಡ್", "ta": "ஜார்கண்ட்"},
    "Karnataka": {"te": "కర్ణాటక", "hi": "कर्नाटक", "kn": "ಕರ್ನಾಟಕ", "ta": "கர்நாடகா"},
    "Kerala": {"te": "కేరళ", "hi": "केरल", "kn": "ಕೇರಳ", "ta": "கேரளா"},
    "Madhya Pradesh": {"te": "మధ్యప్రదేశ్", "hi": "मध्य प्रदेश", "kn": "ಮಧ್ಯ ಪ್ರದೇಶ", "ta": "மத்தியப் பிரதேசம்"},
    "Maharashtra": {"te": "మహారాష్ట్ర", "hi": "महाराष्ट्र", "kn": "ಮಹಾರಾಷ್ಟ್ರ", "ta": "மகாராஷ்டிரா"},
    "Manipur": {"te": "మణిపూర్", "hi": "मणिपुर", "kn": "ಮಣಿಪುರ", "ta": "மணிப்பூர்"},
    "Meghalaya": {"te": "మేఘాలయ", "hi": "मेघालय", "kn": "ಮೇಘಾಲಯ", "ta": "மேகாலயா"},
    "Mizoram": {"te": "మిజోరం", "hi": "मिज़ोरम", "kn": "ಮಿಜೋರಾಂ", "ta": "மிசோரம்"},
    "Nagaland": {"te": "నాగాలాండ్", "hi": "नागालैंड", "kn": "ನಾಗಾಲ್ಯಾಂಡ್", "ta": "நாகாலாந்து"},
    "Odisha": {"te": "ఒడిశా", "hi": "ओडिशा", "kn": "ಒಡಿಶಾ", "ta": "ஒடிசா"},
    "Punjab": {"te": "పంజాబ్", "hi": "पंजाब", "kn": "ಪಂಜಾಬ್", "ta": "பஞ்சாப்"},
    "Rajasthan": {"te": "రాజస్థాన్", "hi": "राजस्थान", "kn": "ರಾಜಸ್ಥಾನ", "ta": "ராஜஸ்தான்"},
    "Sikkim": {"te": "సిక్కిం", "hi": "सिक्किम", "kn": "ಸಿಕ್ಕಿಂ", "ta": "சிக்கிம்"},
    "Tamil Nadu": {"te": "తమిళనాడు", "hi": "तमिलनाडु", "kn": "ತಮಿಳುನಾಡು", "ta": "தமிழ்நாடு"},
    "Telangana": {"te": "తెలంగాణ", "hi": "तेलंगाना", "kn": "ತೆಲಂಗಾಣ", "ta": "தெலுங்கானா"},
    "Tripura": {"te": "త్రిపుర", "hi": "त्रिपुरा", "kn": "ತ್ರಿಪುರಾ", "ta": "திரிபுரா"},
    "Uttar Pradesh": {"te": "ఉత్తర ప్రదేశ్", "hi": "उत्तर प्रदेश", "kn": "ಉತ್ತರ ಪ್ರದೇಶ", "ta": "உத்தரப் பிரதேசம்"},
    "Uttarakhand": {"te": "ఉత్తరాఖండ్", "hi": "उत्तराखंड", "kn": "ಉತ್ತರಾಖಂಡ", "ta": "உத்தரகாண்ட்"},
    "West Bengal": {"te": "పశ్చిమ బెంగాల్", "hi": "पश्चिम बंगाल", "kn": "ಪಶ್ಚಿಮ ಬಂಗಾಳ", "ta": "மேற்கு வங்காளம்"},
    "Andaman and Nicobar Islands": {"te": "అండమాన్ మరియు నికోబార్ దీవులు", "hi": "अंडमान और निकोबार द्वीप समूह", "kn": "ಅಂಡಮಾನ್ ಮತ್ತು ನಿಕೋಬಾರ್ ದ್ವೀಪಗಳು", "ta": "அந்தமான் மற்றும் நிக்கோபார் தீவுகள்"},
    "Chandigarh": {"te": "చండీగఢ్", "hi": "चंडीगढ़", "kn": "ಚಂಡೀಗಢ", "ta": "சண்டிகர்"},
    "Dadra and Nagar Haveli and Daman and Diu": {"te": "దాద్రా మరియు నగర్ హవేలీ మరియు డామన్ మరియు డయ్యూ", "hi": "दादरा और नगर हवेली और दमन और दीव", "kn": "ದಾದ್ರಾ ಮತ್ತು ನಗರ ಹವೇಲಿ ಮತ್ತು ದಮನ್ ಮತ್ತು ದಿಯು", "ta": "தாத்ரா மற்றும் நகர் ஹவேலி மற்றும் டாமன் மற்றும் டையூ"},
    "Delhi": {"te": "ఢిల్లీ", "hi": "दिल्ली", "kn": "ದೆಹಲಿ", "ta": "டெல்லி"},
    "Jammu and Kashmir": {"te": "జమ్మూ మరియు కాశ్మీర్", "hi": "जम्मू और कश्मीर", "kn": "ಜಮ್ಮು ಮತ್ತು ಕಾಶ್ಮೀರ", "ta": "ஜம்மு மற்றும் காஷ்மீர்"},
    "Ladakh": {"te": "లడఖ్", "hi": "लद्दाख", "kn": "ಲಡಾಖ್", "ta": "லடாக்"},
    "Lakshadweep": {"te": "లక్షద్వీప్", "hi": "लक्षद्वीप", "kn": "ಲಕ್ಷದ್ವೀಪ", "ta": "லட்சத்தೀவு"},
    "Puducherry": {"te": "పుదుచ్చేరి", "hi": "पुडुचेरी", "kn": "ಪುದುಚೇರಿ", "ta": "புதுச்சேரி"},
}


def _load_disk_cache() -> dict:
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def translate_location_list(names: list, target_lang: str) -> dict:
    """
    Returns {english_name: localized_name} for any list of states or districts.
    100% offline & instant (no Google rate limits).
    """
    if target_lang == "en" or target_lang not in SCRIPT_MAP:
        return {n: n for n in names}

    disk_cache = _load_disk_cache()
    lang_cache = disk_cache.get(target_lang, {})
    target_script = SCRIPT_MAP[target_lang]

    result = {}
    for n in names:
        if n in STATE_TRANSLATIONS and target_lang in STATE_TRANSLATIONS[n]:
            result[n] = STATE_TRANSLATIONS[n][target_lang]
        elif n in lang_cache and lang_cache[n] and lang_cache[n] != n:
            result[n] = lang_cache[n]
        else:
            try:
                result[n] = transliterate(n.lower(), sanscript.ITRANS, target_script)
            except Exception:
                result[n] = n

    return result