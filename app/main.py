import json
import os
import sys
import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

st.set_page_config(
    page_title="AgriWaste AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

with open("src/i18n/translations.json", "r", encoding="utf-8") as f:
    TRANSLATIONS = json.load(f)

LANG_OPTIONS = {code: data["lang_name"] for code, data in TRANSLATIONS.items()}

# Read language & view from URL, but preserve session_state["started"] when returning from sub-pages
qp = st.query_params
if "lang" in qp and qp["lang"] in LANG_OPTIONS:
    st.session_state["lang"] = qp["lang"]
elif "lang" not in st.session_state:
    st.session_state["lang"] = "en"

if "view" in qp:
    st.session_state["started"] = qp.get("view") == "dashboard"
elif "started" not in st.session_state:
    st.session_state["started"] = False

if "nav_section" not in st.session_state:
    st.session_state["nav_section"] = "Home"

# Custom modern AgriTech CSS
st.markdown(
    """
<style>
[data-testid="stSidebar"] {display: none !important;}
[data-testid="collapsedControl"] {display: none !important;}
header[data-testid="stHeader"] {background: transparent !important;}

.stApp {
    background: linear-gradient(135deg, #F0F7F1 0%, #FFFFFF 48%, #EBF5EC 100%) !important;
}

.block-container {
    padding-top: 1.4rem !important;
    max-width: 1200px !important;
}

.ai-badge {
    display: inline-block;
    background: #E4F2E7;
    color: #1B5E20;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 46px;
    font-weight: 800;
    line-height: 1.15;
    color: #122E1A;
    margin-bottom: 16px;
}

.hero-sub {
    font-size: 17px;
    color: #4A5D4E;
    line-height: 1.55;
    margin-bottom: 24px;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #E1ECE3;
    border-radius: 18px;
    padding: 22px 24px;
    box-shadow: 0 8px 24px rgba(20, 60, 30, 0.06);
    height: 100%;
}

button[kind="primary"] {
    background: linear-gradient(90deg, #1E5629 0%, #2E7D32 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 999px !important;
    font-weight: 600 !important;
    padding: 10px 22px !important;
    box-shadow: 0 4px 14px rgba(30, 86, 41, 0.25) !important;
}
button[kind="primary"]:hover {
    background: linear-gradient(90deg, #16401E 0%, #1E5629 100%) !important;
}

button[kind="secondary"] {
    background: #FFFFFF !important;
    color: #1B3B1E !important;
    border: 1px solid #D3E2D5 !important;
    border-radius: 999px !important;
    font-weight: 600 !important;
}
button[kind="secondary"]:hover {
    background: #F1F8F2 !important;
    border-color: #2E7D32 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;
    border: 1px solid #DCEADF !important;
    border-radius: 20px !important;
    padding: 18px 22px !important;
    box-shadow: 0 12px 32px rgba(20, 60, 30, 0.08) !important;
}

div[data-testid="stRadio"] label {
    font-size: 16px !important;
    font-weight: 500 !important;
    color: #1E3323 !important;
}
</style>
""",
    unsafe_allow_html=True,
)

UI_TEXT = {
    "en": {
        "nav_home": "Home",
        "nav_about": "About",
        "nav_how": "How It Works",
        "nav_feat": "Features",
        "nav_contact": "Contact",
        "home": "🏠 Home / Language",
        "get_started": "Get Started →",
        "learn_more": "Learn More",
        "choose_lang": "🌐 Choose your preferred language",
        "badge_hero": "✦ AI + Quantum Technology",
        "hero_title": "AI &amp; Quantum-Based<br>Post-Harvest<br>Crop Loss Prediction",
        "hero_sub": "Empowering farmers and stakeholders with intelligent insights to reduce post-harvest losses and improve yield outcomes.",
        "p1_title": "📈 Predict Crop Loss",
        "p1_desc": "AI models predict post-harvest loss with high accuracy.",
        "p2_title": "⚛️ Quantum Computing",
        "p2_desc": "Leverages 4-qubit quantum kernels for experimental benchmarking.",
        "p3_title": "🌱 Smart Recommendations",
        "p3_desc": "Get actionable storage, packaging &amp; transport advice.",
        "p4_title": "🌐 Multi-Language Support",
        "p4_desc": "Accessible in English, Telugu, Hindi, Kannada &amp; Tamil.",
        "about_badge": "About AgriWaste AI",
        "about_title": "Building a sustainable future for agriculture",
        "about_intro": "AgriWaste AI is an academic major project that combines **Artificial Intelligence (XGBoost & Random Forest)** and **Quantum Machine Learning (4-Qubit Quantum-Kernel SVM using Qiskit)** to address one of agriculture's biggest challenges—post-harvest crop loss.",
        "about_c1_title": "🎯 Project Objective",
        "about_c1_desc": "To predict spoilage risk percentage and loss quantity (kg) across <b>15 major Indian crops</b> before harvest reaches the market, empowering farmers to take timely preventive action.",
        "about_c2_title": "🔬 Research Gap Explored",
        "about_c2_desc": "Compares Classical ML (XGBoost, Random Forest, RBF-SVM) against a <b>4-qubit ZZFeatureMap Quantum-Kernel SVM</b> on accuracy, F1-score, recall, and execution latency.",
        "how_badge": "Workflow",
        "how_title": "How AgriWaste AI Works",
        "how_steps": [
            ("1️⃣ Select Language", "Choose English, Telugu, Hindi, Kannada, or Tamil on the landing page. It applies across every tool."),
            ("2️⃣ Enter Crop & Weather", "Pick your crop, storage type, packaging, and fetch live temperature & humidity from Open-Meteo."),
            ("3️⃣ AI + SHAP Prediction", "XGBoost predicts loss % and kg, classifies risk (Low/Medium/High), and explains the top 3 factors."),
            ("4️⃣ Action & Voice Advice", "Receive tailored recommendations, listen via gTTS voice output, or test upgrades in the What-If Simulator."),
        ],
        "feat_badge": "Key Capabilities",
        "feat_title": "Core Features of AgriWaste AI",
        "feat_left": [
            "<b>15 Multi-Crop Models:</b> Tomato, Onion, Potato, Banana, Mango, Grapes, Apple, Chilli, Brinjal, Cabbage, Carrot, Rice, Wheat, Groundnut &amp; Cotton.",
            "<b>Live Weather Integration:</b> Real-time temperature &amp; humidity fetching via Open-Meteo for Indian States &amp; Districts.",
            "<b>What-If Simulator:</b> Side-by-side comparison of Current vs. Improved storage/transport plans with saved-kg delta.",
        ],
        "feat_right": [
            "<b>Explainable AI (SHAP):</b> Transparent breakdown of the exact factors driving each prediction.",
            "<b>Quantum vs Classical Lab:</b> Side-by-side benchmarking of XGBoost, Random Forest, Classical SVM &amp; 4-Qubit QSVM.",
            "<b>5-Language Localization &amp; Voice:</b> Full UI translation, offline <code>indic-transliteration</code> for districts, and gTTS audio output.",
        ],
        "contact_badge": "Get in Touch",
        "contact_title": "Contact &amp; Project Team",
        "contact_c1_title": "🎓 Academic Project",
        "contact_c1_p1": "<b>Project Title:</b> AgriWaste AI — AI &amp; Quantum-Based Post-Harvest Crop Loss Prediction",
        "contact_c1_p2": "<b>Tech Stack:</b> Python, Streamlit, XGBoost, Scikit-learn, Qiskit, SHAP, Plotly, gTTS, Open-Meteo API",
        "contact_c2_title": "📬 Reach Out",
        "contact_c2_p1": "Have questions or feedback about the project? Use the language selector on the Home page to explore the live prediction dashboard.",
        "contact_c2_p2": "<b>Support:</b> support@agriwaste-ai.local",
        "nav_hint": "Open any tool below to get started:",
        "card1_title": "🔮 Predict Crop Loss",
        "card1_desc": "Check spoilage risk using live weather, crop details & voice output.",
        "card2_title": "🎛️ What-If Simulator",
        "card2_desc": "Test how better storage or faster transport reduces crop loss.",
        "card3_title": "⚛️ Quantum vs Classical Lab",
        "card3_desc": "Compare XGBoost, Random Forest, SVM & 4-Qubit QSVM.",
        "card4_title": "📊 SHAP Insights",
        "card4_desc": "See which factors cause the most post-harvest crop loss.",
        "open_btn": "Open →",
    },
    "te": {
        "nav_home": "హోమ్",
        "nav_about": "గురించి",
        "nav_how": "పని విధానం",
        "nav_feat": "ఫీచర్లు",
        "nav_contact": "సంప్రదించండి",
        "home": "🏠 హోమ్ / భాష",
        "get_started": "ప్రారంభించండి →",
        "learn_more": "మరిన్ని వివరాలు",
        "choose_lang": "🌐 మీ భాషను ఎంచుకోండి",
        "badge_hero": "✦ AI + క్వాంటం టెక్నాలజీ",
        "hero_title": "AI &amp; క్వాంటం ఆధారిత<br>పంట నష్టం<br>ముందస్తు అంచనా",
        "hero_sub": "పంట కోత తర్వాత జరిగే నష్టాలను తగ్గించి దిగుబడిని పెంచడానికి రైతులకు స్మార్ట్ AI సూచనలు.",
        "p1_title": "📈 పంట నష్టం అంచనా",
        "p1_desc": "AI మోడల్స్ ద్వారా అధిక ఖచ్చితత్వంతో పంట నష్టాన్ని అంచనా వేయండి.",
        "p2_title": "⚛️ క్వాంటం కంప్యూటింగ్",
        "p2_desc": "4-క్యూబిట్ క్వాంటం కెర్నల్స్‌తో ప్రయోగాత్మక బెంచ్‌మార్కింగ్.",
        "p3_title": "🌱 స్మార్ట్ సూచనలు",
        "p3_desc": "నిల్వ, ప్యాకేజింగ్ &amp; రవాణాపై తగిన సలహాలు పొందండి.",
        "p4_title": "🌐 బహుళ భాషా మద్దతు",
        "p4_desc": "ఇంగ్లీష్, తెలుగు, హిందీ, కన్నడ &amp; తమిళ భాషలలో అందుబాటులో.",
        "about_badge": "అగ్రివేస్ట్ AI గురించి",
        "about_title": "వ్యవసాయానికి సుస్థిర భవిష్యత్తును నిర్మించడం",
        "about_intro": "అగ్రివేస్ట్ AI అనేది పంట కోత తర్వాత జరిగే నష్టాలను పరిష్కరించడానికి **ఆర్టిఫిషియల్ ఇంటెలిజెన్స్ (XGBoost & Random Forest)** మరియు **క్వాంటం మెషిన్ లెర్నింగ్ (4-క్యూబిట్ QSVM - Qiskit)** ను కలిపే ప్రధాన విద్యా ప్రాజెక్ట్.",
        "about_c1_title": "🎯 ప్రాజెక్ట్ లక్ష్యం",
        "about_c1_desc": "పంట మార్కెట్‌కు చేరే ముందే <b>15 ప్రధాన భారతీయ పంటల</b> నష్టం శాతం మరియు కిలోల పరిమాణాన్ని అంచనా వేసి రైతులు తగిన జాగ్రత్తలు తీసుకునేలా చేయడం.",
        "about_c2_title": "🔬 పరిశోధనా అంశం",
        "about_c2_desc": "క్లాసికల్ ML (XGBoost, Random Forest, RBF-SVM) మరియు <b>4-క్యూబిట్ ZZFeatureMap క్వాంటం-కెర్నల్ SVM</b> లను ఖచ్చితత్వం, F1-స్కోర్, రీకాల్ మరియు సమయంపై పోల్చడం.",
        "how_badge": "పని విధానం",
        "how_title": "అగ్రివేస్ట్ AI ఎలా పనిచేస్తుంది",
        "how_steps": [
            ("1️⃣ భాషను ఎంచుకోండి", "హోమ్ పేజీలో ఇంగ్లీష్, తెలుగు, హిందీ, కన్నడ లేదా తమిళాన్ని ఎంచుకోండి. ఇది అన్ని పేజీలకు వర్తిస్తుంది."),
            ("2️⃣ పంట & వాతావరణం", "మీ పంట, నిల్వ రకం, ప్యాకేజింగ్ ఎంచుకుని Open-Meteo ద్వారా లైవ్ ఉష్ణోగ్రత & తేమను పొందండి."),
            ("3️⃣ AI + SHAP అంచనా", "XGBoost నష్టం % మరియు కిలోలను అంచనా వేసి, ప్రధాన 3 కారణాలను SHAP ద్వారా వివరిస్తుంది."),
            ("4️⃣ వాయిస్ సలహాలు", "gTTS వాయిస్ ద్వారా సలహాలను వినండి లేదా వాట్-ఇఫ్ సిమ్యులేటర్‌లో మెరుగైన పద్ధతులను పరీక్షించండి."),
        ],
        "feat_badge": "ప్రధాన సామర్థ్యాలు",
        "feat_title": "అగ్రివేస్ట్ AI ప్రధాన ఫీచర్లు",
        "feat_left": [
            "<b>15 పంటల మోడల్స్:</b> టమోటా, ఉల్లిపాయ, బంగాళదుంప, అరటి, మామిడి, ద్రాక్ష, ఆపిల్, మిర్చి, వంకాయ, క్యాబేజీ, క్యారెట్, వరి, గోధుమ, వేరుశనగ &amp; పత్తి.",
            "<b>లైవ్ వాతావరణం:</b> భారతదేశ రాష్ట్రాలు &amp; జిల్లాల కోసం Open-Meteo ద్వారా రియల్-టైమ్ ఉష్ణోగ్రత &amp; తేమ.",
            "<b>వాట్-ఇఫ్ సిమ్యులేటర్:</b> ప్రస్తుత మరియు మెరుగైన నిల్వ/రవాణా పద్ధతుల మధ్య పోలిక.",
        ],
        "feat_right": [
            "<b>వివరణాత్మక AI (SHAP):</b> ప్రతి అంచనాకు గల ఖచ్చితమైన కారణాల విశ్లేషణ.",
            "<b>క్వాంటం vs క్లాసికల్ ల్యాబ్:</b> XGBoost, Random Forest, Classical SVM &amp; 4-క్యూబిట్ QSVM పోలిక.",
            "<b>5 భాషలు &amp; వాయిస్:</b> పూర్తి UI అనువాదం, ఆఫ్‌లైన్ జిల్లాల పేర్లు (<code>indic-transliteration</code>) మరియు gTTS ఆడియో.",
        ],
        "contact_badge": "సంప్రదించండి",
        "contact_title": "సంప్రదింపు &amp; ప్రాజెక్ట్ బృందం",
        "contact_c1_title": "🎓 విద్యా ప్రాజెక్ట్",
        "contact_c1_p1": "<b>ప్రాజెక్ట్ పేరు:</b> అగ్రివేస్ట్ AI — AI &amp; క్వాంటం ఆధారిత పంట నష్టం ముందస్తు అంచనా",
        "contact_c1_p2": "<b>టెక్నాలజీ:</b> Python, Streamlit, XGBoost, Scikit-learn, Qiskit, SHAP, Plotly, gTTS, Open-Meteo API",
        "contact_c2_title": "📬 మాకు తెలియజేయండి",
        "contact_c2_p1": "ఈ ప్రాజెక్ట్ గురించి సందేహాలు లేదా సూచనలు ఉంటే, హోమ్ పేజీలో భాషను ఎంచుకుని డ్యాష్‌బోర్డ్‌ను అన్వేషించండి.",
        "contact_c2_p2": "<b>మద్దతు:</b> support@agriwaste-ai.local",
        "nav_hint": "ప్రారంభించడానికి క్రింది సాధనాన్ని ఎంచుకోండి:",
        "card1_title": "🔮 పంట నష్టం అంచనా",
        "card1_desc": "ప్రస్తుత వాతావరణం మరియు వాయిస్‌తో నష్టం ప్రమాదాన్ని తనిఖీ చేయండి.",
        "card2_title": "🎛️ వాట్-ఇఫ్ సిమ్యులేటర్",
        "card2_desc": "మెరుగైన నిల్వ లేదా రవాణా ద్వారా నష్టం ఎంత తగ్గుతుందో చూడండి.",
        "card3_title": "⚛️ క్వాంటం vs క్లాసికల్ ల్యాబ్",
        "card3_desc": "XGBoost, ర్యాండమ్ ఫారెస్ట్, SVM & 4-క్యూబిట్ QSVM పోలిక.",
        "card4_title": "📊 SHAP AI వివరణలు",
        "card4_desc": "పంట నష్టానికి ప్రధాన కారణాలను చూడండి.",
        "open_btn": "తెరవండి →",
    },
    "hi": {
        "nav_home": "होम",
        "nav_about": "परिचय",
        "nav_how": "कैसे काम करता है",
        "nav_feat": "विशेषताएँ",
        "nav_contact": "संपर्क",
        "home": "🏠 होम / भाषा",
        "get_started": "शुरू करें →",
        "learn_more": "अधिक जानें",
        "choose_lang": "🌐 अपनी पसंदीदा भाषा चुनें",
        "badge_hero": "✦ AI + क्वांटम तकनीक",
        "hero_title": "AI और क्वांटम-आधारित<br>कटाई के बाद<br>फसल नुकसान की भविष्यवाणी",
        "hero_sub": "कटाई के बाद होने वाले नुकसान को कम करने और उपज बढ़ाने के लिए किसानों को स्मार्ट AI सुझाव।",
        "p1_title": "📈 फसल नुकसान अनुमान",
        "p1_desc": "उच्च सटीकता के साथ कटाई के बाद के नुकसान का पूर्वानुमान।",
        "p2_title": "⚛️ क्वांटम कंप्यूटिंग",
        "p2_desc": "प्रयोगात्मक तुलना के लिए 4-क्यूबिट क्वांटम कर्नेल का उपयोग।",
        "p3_title": "🌱 स्मार्ट सुझाव",
        "p3_desc": "भंडारण, पैकेजिंग और परिवहन पर व्यावहारिक सलाह पाएं।",
        "p4_title": "🌐 बहु-भाषा समर्थन",
        "p4_desc": "अंग्रेजी, तेलुगु, हिंदी, कन्नड़ और तमिल में उपलब्ध।",
        "about_badge": "एग्रीवेस्ट AI के बारे में",
        "about_title": "कृषि के लिए एक टिकाऊ भविष्य का निर्माण",
        "about_intro": "एग्रीवेस्ट AI एक प्रमुख शैक्षणिक प्रोजेक्ट है जो **आर्टिफिशियल इंटेलिजेंस (XGBoost & Random Forest)** और **क्वांटम मशीन लर्निंग (Qiskit द्वारा 4-क्यूबिट QSVM)** को मिलाकर फसल नुकसान की समस्या का समाधान करता है।",
        "about_c1_title": "🎯 प्रोजेक्ट का उद्देश्य",
        "about_c1_desc": "फसल के बाजार पहुंचने से पहले <b>15 प्रमुख भारतीय फसलों</b> के नुकसान प्रतिशत और किलो मात्रा की भविष्यवाणी करना ताकि किसान समय पर कदम उठा सकें।",
        "about_c2_title": "🔬 शोध अंतर",
        "about_c2_desc": "सटीकता, F1-स्कोर, रिकॉल और समय पर क्लासिकल ML (XGBoost, Random Forest, RBF-SVM) की तुलना <b>4-क्यूबिट ZZFeatureMap क्वांटम-कर्नेल SVM</b> से करना।",
        "how_badge": "कार्यप्रणाली",
        "how_title": "एग्रीवेस्ट AI कैसे काम करता है",
        "how_steps": [
            ("1️⃣ भाषा चुनें", "होम पेज पर अंग्रेजी, तेलुगु, हिंदी, कन्नड़ या तमिल चुनें। यह पूरे ऐप पर लागू होता है।"),
            ("2️⃣ फसल और मौसम", "अपनी फसल, भंडारण और पैकेजिंग चुनें और Open-Meteo से लाइव तापमान और नमी प्राप्त करें।"),
            ("3️⃣ AI + SHAP अनुमान", "XGBoost नुकसान % और किलो बताता है और SHAP शीर्ष 3 कारणों की व्याख्या करता है।"),
            ("4️⃣ सुझाव और आवाज़", "gTTS आवाज़ के माध्यम से सलाह सुनें या व्हाट-इफ सिम्युलेटर में सुधार का परीक्षण करें।"),
        ],
        "feat_badge": "मुख्य क्षमताएं",
        "feat_title": "एग्रीवेस्ट AI की मुख्य विशेषताएँ",
        "feat_left": [
            "<b>15 बहु-फसल मॉडल:</b> टमाटर, प्याज, आलू, केला, आम, अंगूर, सेब, मिर्च, बैंगन, पत्तागोभी, गाजर, धान, गेहूं, मूंगफली और कपास।",
            "<b>लाइव मौसम एकीकरण:</b> भारतीय राज्यों और जिलों के लिए Open-Meteo के माध्यम से रीयल-टाइम तापमान और नमी।",
            "<b>व्हाट-इफ सिम्युलेटर:</b> वर्तमान और बेहतर भंडारण/परिवहन योजनाओं की तुलना।",
        ],
        "feat_right": [
            "<b>व्याख्या योग्य AI (SHAP):</b> प्रत्येक भविष्यवाणी के पीछे के सटीक कारणों का पारदर्शी विश्लेषण।",
            "<b>क्वांटम बनाम क्लासिकल लैब:</b> XGBoost, Random Forest, क्लासिकल SVM और 4-क्यूबिट QSVM की तुलना।",
            "<b>5-भाषा समर्थन और आवाज़:</b> पूर्ण UI अनुवाद, जिलों के लिए ऑफ़लाइन <code>indic-transliteration</code> और gTTS ऑडियो।",
        ],
        "contact_badge": "संपर्क करें",
        "contact_title": "संपर्क और प्रोजेक्ट टीम",
        "contact_c1_title": "🎓 शैक्षणिक प्रोजेक्ट",
        "contact_c1_p1": "<b>प्रोजेक्ट शीर्षक:</b> एग्रीवेस्ट AI — AI और क्वांटम-आधारित फसल नुकसान की भविष्यवाणी",
        "contact_c1_p2": "<b>तकनीक:</b> Python, Streamlit, XGBoost, Scikit-learn, Qiskit, SHAP, Plotly, gTTS, Open-Meteo API",
        "contact_c2_title": "📬 संपर्क विवरण",
        "contact_c2_p1": "प्रोजेक्ट के बारे में कोई प्रश्न या सुझाव हो तो होम पेज पर भाषा चुनकर डैशबोर्ड देखें।",
        "contact_c2_p2": "<b>सहायता:</b> support@agriwaste-ai.local",
        "nav_hint": "शुरू करने के लिए नीचे से कोई भी विकल्प चुनें:",
        "card1_title": "🔮 फसल नुकसान जांचें",
        "card1_desc": "ताज़ा मौसम और आवाज़ के साथ नुकसान जोखिम जानें।",
        "card2_title": "🎛️ व्हाट-इफ सिम्युलेटर",
        "card2_desc": "बेहतर भंडारण या परिवहन से नुकसान में कमी देखें।",
        "card3_title": "⚛️ क्वांटम बनाम क्लासिकल लैब",
        "card3_desc": "XGBoost, रैंडम फॉरेस्ट, SVM और 4-क्यूबिट QSVM की तुलना।",
        "card4_title": "📊 SHAP AI जानकारी",
        "card4_desc": "देखें कि फसल नुकसान के मुख्य कारण क्या हैं।",
        "open_btn": "खोलें →",
    },
    "kn": {
        "nav_home": "ಹೋಮ್",
        "nav_about": "ಬಗ್ಗೆ",
        "nav_how": "ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ",
        "nav_feat": "ವೈಶಿಷ್ಟ್ಯಗಳು",
        "nav_contact": "ಸಂಪರ್ಕಿಸಿ",
        "home": "🏠 ಹೋಮ್ / ಭಾಷೆ",
        "get_started": "ಪ್ರಾರಂಭಿಸಿ →",
        "learn_more": "ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ",
        "choose_lang": "🌐 ನಿಮ್ಮ ಆದ್ಯತೆಯ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "badge_hero": "✦ AI + ಕ್ವಾಂಟಮ್ ತಂತ್ರಜ್ಞಾನ",
        "hero_title": "AI &amp; ಕ್ವಾಂಟಮ್ ಆಧಾರಿತ<br>ಕೊಯ್ಲಿನ ನಂತರದ<br>ಬೆಳೆ ನಷ್ಟ ಮುನ್ಸೂಚನೆ",
        "hero_sub": "ಕೊಯ್ಲಿನ ನಂತರದ ನಷ್ಟವನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಮತ್ತು ಇಳುವರಿಯನ್ನು ಸುಧಾರಿಸಲು ರೈತರಿಗೆ ಸ್ಮಾರ್ಟ್ AI ಮಾಹಿತಿ.",
        "p1_title": "📈 ಬೆಳೆ ನಷ್ಟ ಅಂದಾಜು",
        "p1_desc": "ಹೆಚ್ಚಿನ ನಿಖರತೆಯೊಂದಿಗೆ ಬೆಳೆ ನಷ್ಟವನ್ನು AI ಮಾದರಿಗಳು ಊಹಿಸುತ್ತವೆ.",
        "p2_title": "⚛️ ಕ್ವಾಂಟಮ್ ಕಂಪ್ಯೂಟಿಂಗ್",
        "p2_desc": "ಪ್ರಾಯೋಗಿಕ ಹೋಲಿಕೆಗಾಗಿ 4-ಕ್ಯೂಬಿಟ್ ಕ್ವಾಂಟಮ್ ಕರ್ನೆಲ್‌ಗಳ ಬಳಕೆ.",
        "p3_title": "🌱 ಸ್ಮಾರ್ಟ್ ಸಲಹೆಗಳು",
        "p3_desc": "ಶೇಖರಣೆ, ಪ್ಯಾಕೇಜಿಂಗ್ &amp; ಸಾರಿಗೆಯ ಬಗ್ಗೆ ಸೂಕ್ತ ಸಲಹೆ ಪಡೆಯಿರಿ.",
        "p4_title": "🌐 ಬಹು-ಭಾಷಾ ಬೆಂಬಲ",
        "p4_desc": "ಇಂಗ್ಲಿಷ್, ತೆಲುಗು, ಹಿಂದಿ, ಕನ್ನಡ &amp; ತಮಿಳಿನಲ್ಲಿ ಲಭ್ಯವಿದೆ.",
        "about_badge": "ಅಗ್ರಿವೇಸ್ಟ್ AI ಬಗ್ಗೆ",
        "about_title": "ಕೃಷಿಗೆ ಸುಸ್ಥಿರ ಭವಿಷ್ಯವನ್ನು ನಿರ್ಮಿಸುವುದು",
        "about_intro": "ಅಗ್ರಿವೇಸ್ಟ್ AI ಒಂದು ಪ್ರಮುಖ ಶೈಕ್ಷಣಿಕ ಯೋಜನೆಯಾಗಿದ್ದು, ಬೆಳೆ ನಷ್ಟವನ್ನು ಕಡಿಮೆ ಮಾಡಲು **AI (XGBoost & Random Forest)** ಮತ್ತು **ಕ್ವಾಂಟಮ್ ಮೆಷಿನ್ ಲೆರ್ನಿಂಗ್ (4-ಕ್ಯೂಬಿಟ್ QSVM - Qiskit)** ಅನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ.",
        "about_c1_title": "🎯 ಯೋಜನೆಯ ಉದ್ದೇಶ",
        "about_c1_desc": "ಬೆಳೆ ಮಾರುಕಟ್ಟೆ ತಲುಪುವ ಮುನ್ನ <b>15 ಪ್ರಮುಖ ಭಾರತೀಯ ಬೆಳೆಗಳ</b> ನಷ್ಟದ ಶೇಕಡಾವಾರು ಮತ್ತು ಕಿಲೋ ಪ್ರಮಾಣವನ್ನು ಊಹಿಸುವುದು.",
        "about_c2_title": "🔬 ಸಂಶೋಧನಾ ಅಂಶ",
        "about_c2_desc": "ಕ್ಲಾಸಿಕಲ್ ML ಮತ್ತು <b>4-ಕ್ಯೂಬಿಟ್ ZZFeatureMap ಕ್ವಾಂಟಮ್-ಕರ್ನೆಲ್ SVM</b> ಅನ್ನು ನಿಖರತೆ ಮತ್ತು ವೇಗದ ಮೇಲೆ ಹೋಲಿಸುವುದು.",
        "how_badge": "ಕಾರ್ಯವಿಧಾನ",
        "how_title": "ಅಗ್ರಿವೇಸ್ಟ್ AI ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ",
        "how_steps": [
            ("1️⃣ ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ", "ಹೋಮ್ ಪೇಜ್‌ನಲ್ಲಿ ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ. ಅದು ಎಲ್ಲಾ ಪುಟಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ."),
            ("2️⃣ ಬೆಳೆ & ಹವಾಮಾನ", "ನಿಮ್ಮ ಬೆಳೆ, ಶೇಖರಣೆ ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು Open-Meteo ಮೂಲಕ ಲೈವ್ ಹವಾಮಾನ ಪಡೆಯಿರಿ."),
            ("3️⃣ AI + SHAP ಅಂದಾಜು", "XGBoost ನಷ್ಟ % ಮತ್ತು ಕಿಲೋ ಅಂದಾಜು ಮಾಡುತ್ತದೆ, SHAP ಪ್ರಮುಖ 3 ಕಾರಣಗಳನ್ನು ತಿಳಿಸುತ್ತದೆ."),
            ("4️⃣ ಧ್ವನಿ ಸಲಹೆಗಳು", "gTTS ಧ್ವನಿ ಮೂಲಕ ಸಲಹೆ ಕೇಳಿ ಅಥವಾ ವಾಟ್-ಇಫ್ ಸಿಮ್ಯುಲೇಟರ್ ಬಳಸಿ."),
        ],
        "feat_badge": "ಪ್ರಮುಖ ಸಾಮರ್ಥ್ಯಗಳು",
        "feat_title": "ಅಗ್ರಿವೇಸ್ಟ್ AI ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳು",
        "feat_left": [
            "<b>15 ಬೆಳೆ ಮಾದರಿಗಳು:</b> ಟೊಮ್ಯಾಟೊ, ಈರುಳ್ಳಿ, ಆಲೂಗಡ್ಡೆ, ಬಾಳೆ, ಮಾವು, ದ್ರಾಕ್ಷಿ, ಸೇಬು, ಮೆಣಸಿನಕಾಯಿ, ಬದನೆ, ಎಲೆಕೋಸು, ಕ್ಯಾರೆಟ್, ಭತ್ತ, ಗೋಧಿ, ನೆಲಗಡಲೆ &amp; ಹತ್ತಿ.",
            "<b>ಲೈವ್ ಹವಾಮಾನ:</b> ಭಾರತದ ರಾಜ್ಯಗಳು ಮತ್ತು ಜಿಲ್ಲೆಗಳಿಗೆ Open-Meteo ಮೂಲಕ ನೈಜ-ಸಮಯದ ತಾಪಮಾನ ಮತ್ತು ತೇವಾಂಶ.",
            "<b>ವಾಟ್-ಇಫ್ ಸಿಮ್ಯುಲೇಟರ್:</b> ಪ್ರಸ್ತುತ ಮತ್ತು ಸುಧಾರಿತ ಶೇಖರಣಾ ಯೋಜನೆಗಳ ಹೋಲಿಕೆ.",
        ],
        "feat_right": [
            "<b>ವಿವರಣಾತ್ಮಕ AI (SHAP):</b> ಪ್ರತಿ ಮುನ್ಸೂಚನೆಯ ಹಿಂದಿನ ಕಾರಣಗಳ ಸ್ಪಷ್ಟ ವಿಶ್ಲೇಷಣೆ.",
            "<b>ಕ್ವಾಂಟಮ್ vs ಕ್ಲಾಸಿಕಲ್ ಲ್ಯಾಬ್:</b> XGBoost, Random Forest, SVM &amp; 4-ಕ್ಯೂಬಿಟ್ QSVM ಹೋಲಿಕೆ.",
            "<b>5 ಭಾಷೆಗಳು &amp; ಧ್ವನಿ:</b> ಸಂಪೂರ್ಣ UI ಅನುವಾದ, ಆಫ್‌ಲೈನ್ ಜಿಲ್ಲಾ ಹೆಸರುಗಳು ಮತ್ತು gTTS ಆಡಿಯೋ.",
        ],
        "contact_badge": "ಸಂಪರ್ಕಿಸಿ",
        "contact_title": "ಸಂಪರ್ಕ &amp; ಯೋಜನಾ ತಂಡ",
        "contact_c1_title": "🎓 ಶೈಕ್ಷಣಿಕ ಯೋಜನೆ",
        "contact_c1_p1": "<b>ಯೋಜನೆ ಹೆಸರು:</b> ಅಗ್ರಿವೇಸ್ಟ್ AI — AI &amp; ಕ್ವಾಂಟಮ್ ಆಧಾರಿತ ಬೆಳೆ ನಷ್ಟ ಮುನ್ಸೂಚನೆ",
        "contact_c1_p2": "<b>ತಂತ್ರಜ್ಞಾನ:</b> Python, Streamlit, XGBoost, Scikit-learn, Qiskit, SHAP, Plotly, gTTS, Open-Meteo API",
        "contact_c2_title": "📬 ಸಂಪರ್ಕ ಮಾಹಿತಿ",
        "contact_c2_p1": "ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಸಲಹೆಗಳಿದ್ದರೆ ಹೋಮ್ ಪೇಜ್‌ನಲ್ಲಿ ಭಾಷೆ ಆಯ್ಕೆಮಾಡಿ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನೋಡಿ.",
        "contact_c2_p2": "<b>ಬೆಂಬಲ:</b> support@agriwaste-ai.local",
        "nav_hint": "ಪ್ರಾರಂಭಿಸಲು ಕೆಳಗಿನ ಆಯ್ಕೆಯನ್ನು ತೆರೆಯಿರಿ:",
        "card1_title": "🔮 ಬೆಳೆ ನಷ್ಟ ಅಂದಾಜು",
        "card1_desc": "ಪ್ರಸ್ತುತ ಹವಾಮಾನ ಮತ್ತು ಧ್ವನಿಯೊಂದಿಗೆ ಅಪಾಯವನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "card2_title": "🎛️ ವಾಟ್-ಇಫ್ ಸಿಮ್ಯುಲೇಟರ್",
        "card2_desc": "ಉತ್ತಮ ಶೇಖರಣೆ/ಸಾರಿಗೆಯಿಂದ ನಷ್ಟ ಎಷ್ಟು ಕಡಿಮೆಯಾಗುತ್ತದೆ ನೋಡಿ.",
        "card3_title": "⚛️ ಕ್ವಾಂಟಮ್ vs ಕ್ಲಾಸಿಕಲ್ ಲ್ಯಾಬ್",
        "card3_desc": "XGBoost, ರ್ಯಾಂಡಮ್ ಫಾರೆಸ್ಟ್, SVM & 4-ಕ್ಯೂಬಿಟ್ QSVM ಹೋಲಿಕೆ.",
        "card4_title": "📊 SHAP AI ವಿವರಣೆಗಳು",
        "card4_desc": "ಬೆಳೆ ನಷ್ಟಕ್ಕೆ ಪ್ರಮುಖ ಕಾರಣಗಳನ್ನು ನೋಡಿ.",
        "open_btn": "ತೆರೆಯಿರಿ →",
    },
    "ta": {
        "nav_home": "முகப்பு",
        "nav_about": "பற்றி",
        "nav_how": "எப்படி செயல்படுகிறது",
        "nav_feat": "அம்சங்கள்",
        "nav_contact": "தொடர்பு",
        "home": "🏠 முகப்பு / மொழி",
        "get_started": "தொடங்கவும் →",
        "learn_more": "மேலும் அறிக",
        "choose_lang": "🌐 உங்கள் விருப்ப மொழியைத் தேர்ந்தெடுக்கவும்",
        "badge_hero": "✦ AI + குவாண்டம் தொழில்நுட்பம்",
        "hero_title": "AI &amp; குவாண்டம் அடிப்படையிலான<br>அறுவடைக்குப் பிந்தைய<br>பயிர் இழப்பு கணிப்பு",
        "hero_sub": "அறுவடைக்குப் பிந்தைய இழப்பைக் குறைத்து விளைச்சலை மேம்படுத்த விவசாயிகளுக்கு ஸ்மார்ட் AI வழிகாட்டுதல்.",
        "p1_title": "📈 பயிர் இழப்பு கணிப்பு",
        "p1_desc": "அதிக துல்லியத்துடன் பயிர் இழப்பை AI மாடல்கள் கணிக்கின்றன.",
        "p2_title": "⚛️ குவாண்டம் கம்ப்யூட்டிங்",
        "p2_desc": "ஒப்பீட்டிற்காக 4-கியூபிட் குவாண்டம் கர்னல்களைப் பயன்படுத்துகிறது.",
        "p3_title": "🌱 ஸ்மார்ட் பரிந்துரைகள்",
        "p3_desc": "சேமிப்பு, பேக்கேஜிங் &amp; போக்குவரத்திற்கான சிறந்த ஆலோசனைகள்.",
        "p4_title": "🌐 பல மொழி ஆதரவு",
        "p4_desc": "ஆங்கிலம், தெலுங்கு, இந்தி, கன்னடம் &amp; தமிழ் மொழிகளில் கிடைக்கிறது.",
        "about_badge": "அக்ரிவேஸ்ட் AI பற்றி",
        "about_title": "விவசாயத்திற்கு நிலையான எதிர்காலத்தை உருவாக்குதல்",
        "about_intro": "அக்ரிவேஸ்ட் AI என்பது பயிர் இழப்பைக் குறைக்க **AI (XGBoost & Random Forest)** மற்றும் **குவாண்டம் மெஷின் லேர்னிங் (4-கியூபிட் QSVM - Qiskit)** ஆகியவற்றை இணைக்கும் ஒரு கல்வித் திட்டமாகும்.",
        "about_c1_title": "🎯 திட்ட நோக்கம்",
        "about_c1_desc": "பயிர் சந்தைக்குச் செல்வதற்கு முன் <b>15 முக்கிய இந்தியப் பயிர்களின்</b> இழப்பு சதவீதம் மற்றும் கிலோ அளவைக் கணிப்பது.",
        "about_c2_title": "🔬 ஆராய்ச்சி ஒப்பீடு",
        "about_c2_desc": "கிளாசிக்கல் ML மற்றும் <b>4-கியூபிட் ZZFeatureMap குவாண்டம்-கர்னல் SVM</b> ஆகியவற்றைத் துல்லியம் மற்றும் வேகத்தில் ஒப்பிடுவது.",
        "how_badge": "செயல்முறை",
        "how_title": "அக்ரிவேஸ்ட் AI எப்படி செயல்படுகிறது",
        "how_steps": [
            ("1️⃣ மொழியைத் தேர்ந்தெடுக்கவும்", "முகப்புப் பக்கத்தில் உங்கள் மொழியைத் தேர்ந்தெடுக்கவும். இது அனைத்துப் பக்கங்களுக்கும் பொருந்தும்."),
            ("2️⃣ பயிர் & வானிலை", "உங்கள் பயிர், சேமிப்பு முறையைத் தேர்ந்தெடுத்து Open-Meteo மூலம் நேரடி வானிலையைப் பெறுங்கள்."),
            ("3️⃣ AI + SHAP கணிப்பு", "XGBoost இழப்பு % மற்றும் கிலோவைக் கணித்து, SHAP மூலம் முக்கிய 3 காரணங்களை விளக்குகிறது."),
            ("4️⃣ குரல் ஆலோசனை", "gTTS குரல் மூலம் ஆலோசனைகளைக் கேட்கவும் அல்லது வாட்-இஃப் சிமுலேட்டரைப் பயன்படுத்தவும்."),
        ],
        "feat_badge": "முக்கிய திறன்கள்",
        "feat_title": "அக்ரிவேஸ்ட் AI முக்கிய அம்சங்கள்",
        "feat_left": [
            "<b>15 பயிர் மாடல்கள்:</b> தக்காளி, வெங்காயம், உருளைக்கிழங்கு, வாழை, மாம்பழம், திராட்சை, ஆப்பிள், மிளகாய், கத்தரி, முட்டைக்கோஸ், கேரட், நெல், கோதுமை, நிலக்கடலை &amp; பருத்தி.",
            "<b>நேரடி வானிலை:</b> இந்திய மாநிலங்கள் &amp; மாவட்டங்களுக்கு Open-Meteo மூலம் நேரடி வெப்பநிலை &amp; ஈரப்பதம்.",
            "<b>வாட்-இஃப் சிமுலேட்டர்:</b> தற்போதைய மற்றும் மேம்படுத்தப்பட்ட சேமிப்புத் திட்டங்களின் ஒப்பீடு.",
        ],
        "feat_right": [
            "<b>விளக்கமளிக்கும் AI (SHAP):</b> ஒவ்வொரு கணிப்புக்கும் பின்னால் உள்ள காரணங்களின் தெளிவான பகுப்பாய்வு.",
            "<b>குவாண்டம் vs கிளாசிக்கல் ஆய்வகம்:</b> XGBoost, Random Forest, SVM &amp; 4-கியூபிட் QSVM ஒப்பீடு.",
            "<b>5 மொழிகள் &amp; குரல்:</b> முழு UI மொழிபெயர்ப்பு, ஆஃப்லைன் மாவட்டப் பெயர்கள் மற்றும் gTTS ஆடியோ.",
        ],
        "contact_badge": "தொடர்பு கொள்ள",
        "contact_title": "தொடர்பு &amp; திட்டக் குழு",
        "contact_c1_title": "🎓 கல்வித் திட்டம்",
        "contact_c1_p1": "<b>திட்டப் பெயர்:</b> அக்ரிவேஸ்ட் AI — AI &amp; குவாண்டம் அடிப்படையிலான பயிர் இழப்பு கணிப்பு",
        "contact_c1_p2": "<b>தொழில்நுட்பம்:</b> Python, Streamlit, XGBoost, Scikit-learn, Qiskit, SHAP, Plotly, gTTS, Open-Meteo API",
        "contact_c2_title": "📬 தொடர்பு விவரம்",
        "contact_c2_p1": "கேள்விகள் அல்லது கருத்துகள் இருந்தால் முகப்புப் பக்கத்தில் மொழியைத் தேர்ந்தெடுத்து டாஷ்போர்டைப் பார்க்கவும்.",
        "contact_c2_p2": "<b>உதவி:</b> support@agriwaste-ai.local",
        "nav_hint": "தொடங்க கீழே உள்ள விருப்பத்தைத் தேர்ந்தெடுக்கவும்:",
        "card1_title": "🔮 பயிர் இழப்பு கணிப்பு",
        "card1_desc": "நேரடி வானிலை மற்றும் குரல் வழிகாட்டியுடன் அபாயத்தை அறியுங்கள்.",
        "card2_title": "🎛️ வாட்-இஃப் சிமுலேட்டர்",
        "card2_desc": "சிறந்த சேமிப்பு/போக்குவரத்து மூலம் இழப்பைக் குறைத்துப் பாருங்கள்.",
        "card3_title": "⚛️ குவாண்டம் vs கிளாசிக்கல் ஆய்வகம்",
        "card3_desc": "XGBoost, ரேண்டம் ஃபாரஸ்ட், SVM & 4-கியூபிட் QSVM ஒப்பீடு.",
        "card4_title": "📊 SHAP AI விளக்கங்கள்",
        "card4_desc": "பயிர் இழப்புக்கான முக்கிய காரணங்களைப் பாருங்கள்.",
        "open_btn": "திற →",
    },
}

# ==========================================================
# VIEW 1: LANDING PAGE
# ==========================================================
if not st.session_state["started"]:
    ut = UI_TEXT[st.session_state["lang"]]

    nb_logo, nb_home, nb_about, nb_how, nb_feat, nb_contact, nb_space = st.columns(
        [2.2, 0.9, 0.9, 1.35, 1.0, 1.05, 1.2]
    )
    with nb_logo:
        st.markdown(
            "<div style='font-size:24px; font-weight:800; color:#1B5E20; padding-top:4px;'>🌾 AgriWaste AI</div>",
            unsafe_allow_html=True,
        )
    with nb_home:
        if st.button(ut["nav_home"], type="primary" if st.session_state["nav_section"] == "Home" else "secondary", use_container_width=True):
            st.session_state["nav_section"] = "Home"
            st.rerun()
    with nb_about:
        if st.button(ut["nav_about"], type="primary" if st.session_state["nav_section"] == "About" else "secondary", use_container_width=True):
            st.session_state["nav_section"] = "About"
            st.rerun()
    with nb_how:
        if st.button(ut["nav_how"], type="primary" if st.session_state["nav_section"] == "How It Works" else "secondary", use_container_width=True):
            st.session_state["nav_section"] = "How It Works"
            st.rerun()
    with nb_feat:
        if st.button(ut["nav_feat"], type="primary" if st.session_state["nav_section"] == "Features" else "secondary", use_container_width=True):
            st.session_state["nav_section"] = "Features"
            st.rerun()
    with nb_contact:
        if st.button(ut["nav_contact"], type="primary" if st.session_state["nav_section"] == "Contact" else "secondary", use_container_width=True):
            st.session_state["nav_section"] = "Contact"
            st.rerun()

    st.write("")
    st.write("")

    if st.session_state["nav_section"] == "Home":
        hero_left, hero_right = st.columns([1.3, 1.0], gap="large")

        with hero_left:
            st.markdown(
                f"""
<span class="ai-badge">{ut['badge_hero']}</span>
<div class="hero-title">{ut['hero_title']}</div>
<div class="hero-sub">{ut['hero_sub']}</div>
""",
                unsafe_allow_html=True,
            )
            b1, _ = st.columns([1.0, 2.2])
            with b1:
                if st.button(ut["learn_more"], use_container_width=True, key="hero_learn"):
                    st.session_state["nav_section"] = "About"
                    st.rerun()

        with hero_right:
            with st.container(border=True):
                st.markdown(f"**{ut['choose_lang']}**")
                selected = st.radio(
                    "Language",
                    options=list(LANG_OPTIONS.keys()),
                    format_func=lambda x: LANG_OPTIONS[x],
                    index=list(LANG_OPTIONS.keys()).index(st.session_state["lang"]),
                    label_visibility="collapsed",
                )
                if selected != st.session_state["lang"]:
                    st.session_state["lang"] = selected
                    st.query_params["lang"] = selected
                    st.rerun()
                st.write("")
                if st.button(ut["get_started"], type="primary", use_container_width=True, key="lang_start"):
                    st.session_state["started"] = True
                    st.query_params["view"] = "dashboard"
                    st.query_params["lang"] = st.session_state["lang"]
                    st.rerun()

        st.write("")
        st.write("")

        p1, p2, p3, p4 = st.columns(4, gap="medium")
        with p1:
            st.markdown(
                f"<div class='info-card'><b>{ut['p1_title']}</b><br><span style='color:#4A5D4E; font-size:14px;'>{ut['p1_desc']}</span></div>",
                unsafe_allow_html=True,
            )
        with p2:
            st.markdown(
                f"<div class='info-card'><b>{ut['p2_title']}</b><br><span style='color:#4A5D4E; font-size:14px;'>{ut['p2_desc']}</span></div>",
                unsafe_allow_html=True,
            )
        with p3:
            st.markdown(
                f"<div class='info-card'><b>{ut['p3_title']}</b><br><span style='color:#4A5D4E; font-size:14px;'>{ut['p3_desc']}</span></div>",
                unsafe_allow_html=True,
            )
        with p4:
            st.markdown(
                f"<div class='info-card'><b>{ut['p4_title']}</b><br><span style='color:#4A5D4E; font-size:14px;'>{ut['p4_desc']}</span></div>",
                unsafe_allow_html=True,
            )

    elif st.session_state["nav_section"] == "About":
        st.markdown(f"<span class='ai-badge'>{ut['about_badge']}</span>", unsafe_allow_html=True)
        st.markdown(f"<div class='hero-title' style='font-size:38px;'>{ut['about_title']}</div>", unsafe_allow_html=True)
        st.write(ut["about_intro"])
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.markdown(
                f"<div class='info-card'><h4>{ut['about_c1_title']}</h4><p>{ut['about_c1_desc']}</p></div>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"<div class='info-card'><h4>{ut['about_c2_title']}</h4><p>{ut['about_c2_desc']}</p></div>",
                unsafe_allow_html=True,
            )

    elif st.session_state["nav_section"] == "How It Works":
        st.markdown(f"<span class='ai-badge'>{ut['how_badge']}</span>", unsafe_allow_html=True)
        st.markdown(f"<div class='hero-title' style='font-size:38px;'>{ut['how_title']}</div>", unsafe_allow_html=True)
        cols = st.columns(4, gap="medium")
        for col, (title, desc) in zip(cols, ut["how_steps"]):
            with col:
                st.markdown(
                    f"<div class='info-card'><h4>{title}</h4><p style='color:#4A5D4E;'>{desc}</p></div>",
                    unsafe_allow_html=True,
                )

    elif st.session_state["nav_section"] == "Features":
        st.markdown(f"<span class='ai-badge'>{ut['feat_badge']}</span>", unsafe_allow_html=True)
        st.markdown(f"<div class='hero-title' style='font-size:38px;'>{ut['feat_title']}</div>", unsafe_allow_html=True)
        f1, f2 = st.columns(2, gap="large")
        with f1:
            items_html = "".join(f"<li>{item}</li>" for item in ut["feat_left"])
            st.markdown(f"<div class='info-card'><ul>{items_html}</ul></div>", unsafe_allow_html=True)
        with f2:
            items_html = "".join(f"<li>{item}</li>" for item in ut["feat_right"])
            st.markdown(f"<div class='info-card'><ul>{items_html}</ul></div>", unsafe_allow_html=True)

    elif st.session_state["nav_section"] == "Contact":
        st.markdown(f"<span class='ai-badge'>{ut['contact_badge']}</span>", unsafe_allow_html=True)
        st.markdown(f"<div class='hero-title' style='font-size:38px;'>{ut['contact_title']}</div>", unsafe_allow_html=True)
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.markdown(
                f"<div class='info-card'><h4>{ut['contact_c1_title']}</h4><p>{ut['contact_c1_p1']}</p><p>{ut['contact_c1_p2']}</p></div>",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"<div class='info-card'><h4>{ut['contact_c2_title']}</h4><p>{ut['contact_c2_p1']}</p><p>{ut['contact_c2_p2']}</p></div>",
                unsafe_allow_html=True,
            )

# ==========================================================
# VIEW 2: MAIN 4-TAB DASHBOARD
# ==========================================================
else:
    lang = st.session_state["lang"]
    t = TRANSLATIONS[lang]
    ut = UI_TEXT[lang]

    top_left, _ = st.columns([1.4, 4.6])
    with top_left:
        if st.button(ut["home"], use_container_width=True):
            st.session_state["started"] = False
            st.query_params.clear()
            st.query_params["lang"] = lang
            st.session_state["nav_section"] = "Home"
            st.rerun()

    st.markdown(
        f"<h1 style='text-align:center; color:#144917; margin-bottom:4px;'>🌾 {t['app_title']}</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='text-align:center; color:#4A5D4E; font-size:18px; margin-bottom:24px;'>{t['subtitle']}</p>",
        unsafe_allow_html=True,
    )
    st.markdown(f"**{ut['nav_hint']}**")

    c1, c2 = st.columns(2, gap="large")
    with c1:
        with st.container(border=True):
            st.subheader(ut["card1_title"])
            st.write(ut["card1_desc"])
            if st.button(ut["open_btn"], key="go_pred", type="primary", use_container_width=True):
                st.session_state["started"] = True
                st.switch_page("pages/1_Predict_Loss.py")

        with st.container(border=True):
            st.subheader(ut["card3_title"])
            st.write(ut["card3_desc"])
            if st.button(ut["open_btn"], key="go_lab", use_container_width=True):
                st.session_state["started"] = True
                st.switch_page("pages/3_Quantum_vs_Classical_Lab.py")

    with c2:
        with st.container(border=True):
            st.subheader(ut["card2_title"])
            st.write(ut["card2_desc"])
            if st.button(ut["open_btn"], key="go_whatif", use_container_width=True):
                st.session_state["started"] = True
                st.switch_page("pages/2_What_If_Simulator.py")

        with st.container(border=True):
            st.subheader(ut["card4_title"])
            st.write(ut["card4_desc"])
            if st.button(ut["open_btn"], key="go_shap", use_container_width=True):
                st.session_state["started"] = True
                st.switch_page("pages/4_SHAP_Insights.py")