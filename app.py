import streamlit as st
import easyocr
import numpy as np
from PIL import Image
import gc
import time

from ingredients import HARMFUL_INGREDIENTS
from suggestions import SUGGESTIONS

# =========================================================
# CONFIG
# =========================================================

if "lang" not in st.session_state:
    st.session_state.lang = "EN"

st.set_page_config(
    page_title="AI Health Scanner",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)
# =========================================================
# TRANSLATIONS
# =========================================================

translations = {
    "EN": {
    "scanner_title": "🧬 AI Health Scanner",
    "subtitle": "Analyze ingredients using AI-powered health detection",

    "choose_options": "Choose options",
    "language": "🌍 Language",
    "health_profile": "🩺 Health Profile",
    "alternatives": "🔄 Recommended Alternatives",
    "instructions_title": "📋 Instructions",
    "ai_warning": "🧠 AI detected potentially harmful ingredients associated with increased health risks.",

    "tabs": ["📸 Camera", "📁 Upload", "⌨️ Manual"],

    "instructions": [
        "Take a clear photo of ingredients",
        "Ensure label visibility",
        "Select your health profile",
        "Run AI analysis"
    ],

    "risk_index_title": "Quick Overview",
    "ingredients": "Ingredients Found",
    "risk_label": "Risk Level",
    "status_good": "SAFE",
    "status_bad": "RISKY",
    "found_title": "Detected Harmful Ingredients",
    "no_found": "No harmful ingredients detected.",
    "ocr_view": "OCR Extracted Text",
    "analyze_btn": "🔍 ANALYZE",
    "health_effects": "🧪 Health Effects",

    "diabetes": "Diabetes",
    "heart": "Heart",
    "hypertension": "Hypertension",
    "asthma": "Asthma",
    "allergies": "Allergies",
    "kidney": "Kidney"
},

    "BG": {
    "scanner_title": "🧬 AI здравен скенер",
    "subtitle": "Анализ на съставки чрез AI детекция",

    "choose_options": "Изберете опции",
    "language": "🌍 Език",
    "health_profile": "🩺 Здравен профил",
    "alternatives": "🔄 Препоръчани алтернативи",
    "instructions_title": "📋 Инструкции",
    "ai_warning": "🧠 AI засече потенциално вредни съставки.",

    "tabs": ["📸 Камера", "📁 Качване", "⌨️ Ръчно"],

    "instructions": [
        "Направете ясна снимка",
        "Уверете се, че етикетът се вижда",
        "Изберете здравен профил",
        "Стартирайте анализ"
    ],

    "risk_index_title": "Бърз преглед",
    "ingredients": "Открити съставки",
    "risk_label": "Ниво на риск",
    "status_good": "БЕЗОПАСНО",
    "status_bad": "РИСКОВО",
    "found_title": "Опасни съставки",
    "no_found": "Не са открити опасни съставки.",
    "ocr_view": "OCR текст",
    "analyze_btn": "🔍 АНАЛИЗ",
    "health_effects": "🧪 Здравни ефекти",

    "diabetes": "Диабет",
    "heart": "Сърце",
    "hypertension": "Хипертония",
    "asthma": "Астма",
    "allergies": "Алергии",
    "kidney": "Бъбреци"
},

    "DE": {
    "scanner_title": "🧬 KI Gesundheits-Scanner",
    "subtitle": "Analyse von Inhaltsstoffen mit KI",

    "choose_options": "Optionen wählen", 
    "language": "🌍 Sprache",
    "health_profile": "🩺 Gesundheitsprofil",
    "alternatives": "🔄 Bessere Alternativen",
    "instructions_title": "📋 Anleitung",
    "ai_warning": "🧠 KI hat potenziell schädliche Inhaltsstoffe erkannt.",

    "tabs": ["📸 Kamera", "📁 Upload", "⌨️ Manuell"],

    "instructions": [
        "Machen Sie ein klares Foto",
        "Etikett muss sichtbar sein",
        "Gesundheitsprofil wählen",
        "Analyse starten"
    ],

    "risk_index_title": "Schnellübersicht",
    "ingredients": "Gefundene Zutaten",
    "risk_label": "Risikostufe",
    "status_good": "SICHER",
    "status_bad": "RISIKO",
    "found_title": "Gefährliche Inhaltsstoffe",
    "no_found": "Keine gefährlichen Inhaltsstoffe gefunden.",
    "ocr_view": "OCR Text",
    "analyze_btn": "🔍 ANALYSIEREN",
    "health_effects": "🧪 Gesundheitliche Auswirkungen",

    "diabetes": "Diabetes",
    "heart": "Herz",
    "hypertension": "Bluthochdruck",
    "asthma": "Asthma",
    "allergies": "Allergien",
    "kidney": "Niere"
},

    "GR": {
    "scanner_title": "🧬 AI σαρωτής υγείας",
    "subtitle": "Ανάλυση συστατικών με AI",

    "choose_options": "Επιλέξτε επιλογές",
    "language": "🌍 Γλώσσα",
    "health_profile": "🩺 Προφίλ Υγείας",
    "alternatives": "🔄 Εναλλακτικές",
    "instructions_title": "📋 Οδηγίες",
    "ai_warning": "🧠 Η AI εντόπισε πιθανά επιβλαβή συστατικά.",

    "tabs": ["📸 Κάμερα", "📁 Ανέβασμα", "⌨️ Χειροκίνητα"],

    "instructions": [
        "Βγάλτε καθαρή φωτογραφία",
        "Βεβαιωθείτε ότι φαίνεται η ετικέτα",
        "Επιλέξτε προφίλ υγείας",
        "Ξεκινήστε ανάλυση"
    ],

    "risk_index_title": "Γρήγορη επισκόπηση",
    "ingredients": "Συστατικά",
    "risk_label": "Επίπεδο κινδύνου",
    "status_good": "ΑΣΦΑΛΕΣ",
    "status_bad": "ΕΠΙΚΙΝΔΥΝΟ",
    "found_title": "Επικίνδυνα συστατικά",
    "no_found": "Δεν βρέθηκαν επικίνδυνα συστατικά.",
    "ocr_view": "OCR κείμενο",
    "analyze_btn": "🔍 ΑΝΑΛΥΣΗ",
    "health_effects": "🧪 Επιπτώσεις στην υγεία",

    "diabetes": "Διαβήτης",
    "heart": "Καρδιά",
    "hypertension": "Υπέρταση",
    "asthma": "Άσθμα",
    "allergies": "Αλλεργίες",
    "kidney": "Νεφρά"
}
}
# =========================================================
# LANG
# =========================================================
lang_options = list(translations.keys())

# =========================================================
# GLOBAL CSS
# =========================================================
st.markdown("""
<style>

/* =========================================================
   GLOBAL
========================================================= */

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
    color: white !important;
}

/* MAIN APP */
.stApp {
    background:
        radial-gradient(circle at top,
        rgba(124,92,255,0.10),
        transparent 35%),
        #0f1117;

    color: white !important;
}

/* FORCE ALL TEXT WHITE */
h1, h2, h3, h4, h5, h6,
p, span, label, div,
textarea, input,
small, strong {

    color: white !important;
}

/* =========================================================
   SIDEBAR
========================================================= */

section[data-testid="stSidebar"] {
    background: #0b0d13;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* =========================================================
   HERO
========================================================= */

.hero {

    padding: 45px;
    border-radius: 30px;

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.06),
            rgba(255,255,255,0.02)
        );

    border: 1px solid rgba(255,255,255,0.08);

    backdrop-filter: blur(18px);

    box-shadow:
        0 10px 40px rgba(0,0,0,0.35),
        inset 0 1px 0 rgba(255,255,255,0.05);

    text-align: center;

    margin-bottom: 35px;

    transition: 0.3s ease;
}

.hero:hover {
    transform: translateY(-2px);

    box-shadow:
        0 18px 50px rgba(124,92,255,0.18);
}

.hero h1 {

    font-size: 62px;
    font-weight: 800;

    margin-bottom: 10px;

    text-shadow:
        0 0 25px rgba(255,255,255,0.15);
}

.hero p {

    color: rgba(255,255,255,0.75) !important;

    font-size: 20px;
}

/* =========================================================
   TABS
========================================================= */

.stTabs [data-baseweb="tab-list"] {

    gap: 10px;
    background: transparent;
}

.stTabs [data-baseweb="tab"] {

    background: rgba(255,255,255,0.03);

    border-radius: 14px;

    padding: 10px 22px;

    transition: 0.25s ease;

    border: 1px solid rgba(255,255,255,0.05);
}

.stTabs [data-baseweb="tab"]:hover {

    background: rgba(124,92,255,0.15);

    transform: translateY(-2px);
}

.stTabs [aria-selected="true"] {

    background:
        linear-gradient(
            135deg,
            rgba(124,92,255,0.30),
            rgba(124,92,255,0.10)
        ) !important;

    border: 1px solid rgba(124,92,255,0.45);

    box-shadow:
        0 0 20px rgba(124,92,255,0.15);
}

/* =========================================================
   BUTTONS
========================================================= */

.stButton > button {

    width: 100%;
    height: 58px;

    border-radius: 18px;
    border: none;

    background:
        linear-gradient(
            135deg,
            #7c5cff,
            #5d3df5
        );

    color: white !important;

    font-size: 18px;
    font-weight: 700;

    transition: 0.25s ease;

    box-shadow:
        0 8px 25px rgba(124,92,255,0.35);
}

.stButton > button:hover {

    transform:
        translateY(-3px)
        scale(1.01);

    box-shadow:
        0 14px 35px rgba(124,92,255,0.5);
}

/* =========================================================
   INPUTS
========================================================= */

textarea,
input {

    background: rgba(255,255,255,0.04) !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    border-radius: 16px !important;

    color: white !important;

    transition: 0.25s ease;
}

textarea:focus,
input:focus {

    border:
        1px solid rgba(124,92,255,0.5) !important;

    box-shadow:
        0 0 15px rgba(124,92,255,0.25) !important;
}

/* =========================================================
   FILE UPLOADER
========================================================= */

[data-testid="stFileUploader"] {

    border:
        2px dashed rgba(255,255,255,0.12);

    border-radius: 22px;

    padding: 25px;

    background:
        rgba(255,255,255,0.03);

    transition: 0.25s ease;
}

[data-testid="stFileUploader"]:hover {

    border:
        2px dashed rgba(124,92,255,0.45);

    background:
        rgba(124,92,255,0.06);
}

/* =========================================================
   GLASS CARDS
========================================================= */

.glass-card {

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.06),
            rgba(255,255,255,0.02)
        );

    border:
        1px solid rgba(255,255,255,0.08);

    border-radius: 26px;

    padding: 28px;

    min-height: 180px;

    text-align: center;

    backdrop-filter: blur(14px);

    box-shadow:
        0 10px 35px rgba(0,0,0,0.35);

    transition: 0.3s ease;
}

.glass-card:hover {

    transform:
        translateY(-5px)
        scale(1.02);

    box-shadow:
        0 18px 40px rgba(124,92,255,0.15);
}

.glass-card h1 {

    font-size: 48px;
}

.glass-card h2 {

    font-size: 38px;
}

/* =========================================================
   RISK BAR
========================================================= */

.risk-wrapper {

    width: 100%;
    height: 22px;

    background: rgba(255,255,255,0.05);

    border-radius: 999px;

    overflow: hidden;

    margin-top: 20px;
    margin-bottom: 20px;
}

.risk-bar {

    height: 100%;

    border-radius: 999px;

    background:
        linear-gradient(
            90deg,
            #ffcc70,
            #ff8c42,
            #ff3b30
        );

    box-shadow:
        0 0 25px rgba(255,80,50,0.4);

    animation: pulse 2s infinite;
}

@keyframes pulse {

    0% {
        filter: brightness(1);
    }

    50% {
        filter: brightness(1.15);
    }

    100% {
        filter: brightness(1);
    }
}

/* =========================================================
   CHIPS
========================================================= */

.chip {

    display: inline-block;

    padding: 10px 16px;

    margin: 6px;

    border-radius: 999px;

    background:
        rgba(255,80,60,0.12);

    border:
        1px solid rgba(255,80,60,0.35);

    color: white !important;

    font-size: 14px;
    font-weight: 600;

    transition: 0.25s ease;
}

.chip:hover {

    transform:
        translateY(-2px)
        scale(1.05);

    background:
        rgba(255,80,60,0.22);

    box-shadow:
        0 0 18px rgba(255,80,60,0.25);
}

/* =========================================================
   EXPANDERS
========================================================= */

details {

    background:
        rgba(255,255,255,0.03);

    border-radius: 18px;

    border:
        1px solid rgba(255,255,255,0.05);

    padding: 12px;

    transition: 0.25s ease;
}

details:hover {

    border:
        1px solid rgba(124,92,255,0.25);

    box-shadow:
        0 0 20px rgba(124,92,255,0.08);
}

/* =========================================================
   AI BOX
========================================================= */

.ai-box {

    background:
        linear-gradient(
            145deg,
            rgba(124,92,255,0.18),
            rgba(124,92,255,0.05)
        );

    border:
        1px solid rgba(124,92,255,0.35);

    padding: 20px;

    border-radius: 18px;

    margin-top: 20px;
    margin-bottom: 20px;

    animation: glow 3s infinite;
}

@keyframes glow {

    0% {
        box-shadow:
            0 0 10px rgba(124,92,255,0.10);
    }

    50% {
        box-shadow:
            0 0 25px rgba(124,92,255,0.20);
    }

    100% {
        box-shadow:
            0 0 10px rgba(124,92,255,0.10);
    }
}

/* =========================================================
   IMAGE HOVER
========================================================= */

img {

    border-radius: 18px;

    transition: 0.3s ease;
}

img:hover {

    transform: scale(1.01);

    box-shadow:
        0 0 30px rgba(255,255,255,0.08);
}

/* =========================================================
   SCROLLBAR
========================================================= */

::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-thumb {

    background:
        rgba(124,92,255,0.4);

    border-radius: 999px;
}

/* =========================================================
   HIDE STREAMLIT STUFF
========================================================= */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# COMPLETE DROPDOWN + MENU FIX
# THIS OVERRIDES STREAMLIT INTERNAL WHITE MENUS
# =========================================================

st.markdown("""
<style>

/* =========================================================
   SELECTBOX MAIN
========================================================= */

.stSelectbox div[data-baseweb="select"] > div {

    background: #161922 !important;
    color: white !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    border-radius: 14px !important;
}

/* Text inside selectbox */
.stSelectbox * {

    color: white !important;
}

/* =========================================================
   DROPDOWN MENU CONTAINER
========================================================= */

div[data-baseweb="popover"] {

    background: #161922 !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    border-radius: 14px !important;
}

/* =========================================================
   DROPDOWN LIST
========================================================= */

ul {

    background: #161922 !important;
}

/* =========================================================
   EACH OPTION
========================================================= */

li {

    background: #161922 !important;

    color: white !important;
}

/* Option hover */
li:hover {

    background:
        rgba(124,92,255,0.20) !important;

    color: white !important;
}

/* =========================================================
   STREAMLIT OPTION FIX
========================================================= */

div[role="listbox"] {

    background: #161922 !important;
}

/* Options */
div[role="option"] {

    background: #161922 !important;

    color: white !important;
}

/* Hovered option */
div[role="option"]:hover {

    background:
        rgba(124,92,255,0.20) !important;

    color: white !important;
}

/* Selected option */
div[aria-selected="true"] {

    background:
        rgba(124,92,255,0.30) !important;

    color: white !important;
}

/* =========================================================
   MULTISELECT
========================================================= */

.stMultiSelect div[data-baseweb="select"] {

    background: #161922 !important;
}

/* Selected tags */
[data-baseweb="tag"] {

    background:
        rgba(124,92,255,0.25) !important;

    color: white !important;

    border:
        1px solid rgba(124,92,255,0.35) !important;
}

/* =========================================================
   INPUT TEXT
========================================================= */

input {

    color: white !important;
    background: transparent !important;
}

/* Placeholder */
input::placeholder {

    color:
        rgba(255,255,255,0.45) !important;
}

/* =========================================================
   MARKDOWN DROPDOWNS / EXPANDERS
========================================================= */

details,
summary {

    color: white !important;
}

/* =========================================================
   FORCE DARK MENU EVERYWHERE
========================================================= */

[data-baseweb="menu"] {

    background: #161922 !important;

    color: white !important;
}

[data-baseweb="menu"] * {

    color: white !important;
}

/* =========================================================
   REMOVE WHITE BACKGROUND FROM HIDDEN ELEMENTS
========================================================= */

[data-baseweb="popover"] * {

    background-color: transparent;
}

/* Re-apply dark bg to actual options */
div[role="option"] {

    background: #161922 !important;
}

/* =========================================================
   FIX STREAMLIT SEARCH INPUT INSIDE DROPDOWN
========================================================= */

[data-baseweb="input"] {

    background: #161922 !important;
}

[data-baseweb="input"] input {

    background: #161922 !important;
    color: white !important;
}

/* =========================================================
   SCROLLBAR INSIDE DROPDOWNS
========================================================= */

::-webkit-scrollbar {

    width: 8px;
}

::-webkit-scrollbar-thumb {

    background:
        rgba(124,92,255,0.35);

    border-radius: 999px;
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# NUCLEAR OVERRIDE FIX
# STREAMLIT USES IFRAME + SHADOW DOM-LIKE LAYERS
# THIS FORCE-OVERRIDES EVERYTHING
# =========================================================

st.markdown("""
<style>

/* =========================================================
   FORCE ALL TEXT INPUTS DARK
========================================================= */

textarea,
textarea:focus,
textarea:hover,
input,
input:focus,
input:hover {

    background: #161922 !important;
    color: white !important;

    -webkit-text-fill-color: white !important;

    border:
        1px solid rgba(255,255,255,0.10) !important;
}

/* =========================================================
   STREAMLIT TEXT AREA WRAPPER
========================================================= */

[data-testid="stTextArea"] textarea {

    background: #161922 !important;

    color: white !important;

    -webkit-text-fill-color: white !important;

    caret-color: white !important;

    border-radius: 18px !important;

    padding: 18px !important;
}

/* =========================================================
   FILE UPLOADER REAL FIX
========================================================= */

[data-testid="stFileUploader"] {

    background: #161922 !important;

    color: white !important;

    border:
        2px dashed rgba(124,92,255,0.35) !important;
}

/* EVERYTHING INSIDE FILE UPLOADER */
[data-testid="stFileUploader"] * {

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* Upload icon */
[data-testid="stFileUploader"] svg {

    fill: white !important;
}

/* Upload button */
[data-testid="stFileUploader"] button {

    background: #7c5cff !important;

    color: white !important;

    border: none !important;
}

/* =========================================================
   CAMERA INPUT REAL FIX
========================================================= */

[data-testid="stCameraInput"] {

    background: #161922 !important;

    color: white !important;

    border-radius: 22px !important;
}

/* EVERYTHING INSIDE CAMERA */
[data-testid="stCameraInput"] * {

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* Camera SVG icons */
[data-testid="stCameraInput"] svg {

    fill: white !important;
}

/* Camera buttons */
[data-testid="stCameraInput"] button {

    background: #7c5cff !important;

    color: white !important;

    border: none !important;
}

/* =========================================================
   SELECTBOX ACTUAL FIX
========================================================= */

/* Main box */
[data-baseweb="select"] {

    background: #161922 !important;

    color: white !important;
}

/* Inner container */
[data-baseweb="select"] > div {

    background: #161922 !important;

    color: white !important;

    border:
        1px solid rgba(255,255,255,0.10) !important;
}

/* EVERYTHING INSIDE */
[data-baseweb="select"] * {

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* Dropdown popup */
[data-baseweb="popover"] {

    background: #161922 !important;
}

/* Dropdown popup EVERYTHING */
[data-baseweb="popover"] * {

    background: #161922 !important;

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* ACTUAL OPTION ITEMS */
[role="option"] {

    background: #161922 !important;

    color: white !important;
}

/* Hover option */
[role="option"]:hover {

    background:
        rgba(124,92,255,0.25) !important;
}

/* Selected option */
[aria-selected="true"] {

    background:
        rgba(124,92,255,0.35) !important;

    color: white !important;
}

/* =========================================================
   MULTISELECT TAGS
========================================================= */

[data-baseweb="tag"] {

    background:
        rgba(124,92,255,0.25) !important;

    color: white !important;

    border:
        1px solid rgba(124,92,255,0.35) !important;
}

/* =========================================================
   FIX WHITE PLACEHOLDERS
========================================================= */

::placeholder {

    color:
        rgba(255,255,255,0.45) !important;
}

/* =========================================================
   FIX LABELS
========================================================= */

label,
small,
span,
p,
div {

    color: white !important;
}

/* =========================================================
   FIX STREAMLIT GENERATED CLASSES
========================================================= */

.st-emotion-cache-16txtl3,
.st-emotion-cache-1r4qj8v,
.st-emotion-cache-13k62yr,
.st-emotion-cache-ue6h4q,
.st-emotion-cache-1erivf3 {

    color: white !important;

    background: #161922 !important;
}

/* =========================================================
   FORCE SVG ICONS WHITE
========================================================= */

svg {

    fill: white !important;
}

/* =========================================================
   FIX BUTTON TEXT
========================================================= */

button {

    color: white !important;
}

/* =========================================================
   KILL ALL WHITE BACKGROUNDS
========================================================= */

section,
div,
textarea,
input {

    background-color: transparent;
}

/* RE-APPLY DARK TO IMPORTANT CONTAINERS */
[data-testid="stTextArea"],
[data-testid="stFileUploader"],
[data-testid="stCameraInput"],
[data-baseweb="select"] {

    background: #161922 !important;
}

/* =========================================================
   REMOVE BRIGHT FOCUS OUTLINES
========================================================= */

*:focus {

    outline: none !important;

    box-shadow:
        0 0 0 1px rgba(124,92,255,0.35) !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* =========================================================
   INNER DROPZONE (THE WHITE AREA)
========================================================= */

[data-testid="stFileUploaderDropzone"] {

    background: #161922 !important;

    border:
        1px dashed rgba(124,92,255,0.35) !important;

    border-radius: 18px !important;

    color: white !important;
}

/* EVERYTHING INSIDE DROPZONE */
[data-testid="stFileUploaderDropzone"] * {

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* INNER CONTAINER */
[data-testid="stFileUploaderDropzone"] div {

    background: transparent !important;
}

/* TEXT */
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] p {

    color:
        rgba(255,255,255,0.75) !important;
}

/* SVG ICON */
[data-testid="stFileUploaderDropzone"] svg {

    fill: white !important;
}

/* BROWSE FILE BUTTON */
[data-testid="stFileUploaderDropzone"] button {

    background:
        linear-gradient(
            135deg,
            #7c5cff,
            #5d3df5
        ) !important;

    color: white !important;

    border: none !important;

    border-radius: 12px !important;
}

/* HOVER */
[data-testid="stFileUploaderDropzone"]:hover {

    border:
        1px dashed rgba(124,92,255,0.65) !important;

    background:
        rgba(124,92,255,0.04) !important;
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# CAMERA PLACEHOLDER / PERMISSION SCREEN FIX
# THIS fixes the giant white/gray camera area
# =========================================================

st.markdown("""
<style>

/* =========================================================
   CAMERA CONTAINER
========================================================= */

[data-testid="stCameraInput"] {

    background: transparent !important;
}

/* =========================================================
   ACTUAL CAMERA PLACEHOLDER AREA
========================================================= */

[data-testid="stCameraInput"] > div {

    background: #161922 !important;

    border-radius: 24px !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    overflow: hidden !important;
}

/* =========================================================
   VIDEO / PREVIEW AREA
========================================================= */

[data-testid="stCameraInput"] video {

    background: #161922 !important;

    border-radius: 20px !important;
}

/* =========================================================
   PERMISSION PLACEHOLDER
========================================================= */

[data-testid="stCameraInput"] div[style*="background"] {

    background: #161922 !important;
}

/* =========================================================
   CAMERA MESSAGE TEXT
========================================================= */

[data-testid="stCameraInput"] p,
[data-testid="stCameraInput"] span,
[data-testid="stCameraInput"] small,
[data-testid="stCameraInput"] label {

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* =========================================================
   CAMERA ICON
========================================================= */

[data-testid="stCameraInput"] svg {

    fill: white !important;
}

/* =========================================================
   CAMERA BUTTONS
========================================================= */

[data-testid="stCameraInput"] button {

    background:
        linear-gradient(
            135deg,
            #7c5cff,
            #5d3df5
        ) !important;

    color: white !important;

    border: none !important;

    border-radius: 14px !important;
}

/* =========================================================
   FORCE DARK BACKGROUND INSIDE CAMERA AREA
========================================================= */

[data-testid="stCameraInput"] * {

    background-color: transparent !important;
}

/* Re-apply dark bg to actual display area */
[data-testid="stCameraInput"] video,
[data-testid="stCameraInput"] > div {

    background: #161922 !important;
}

/* =========================================================
   REMOVE LIGHT OVERLAY
========================================================= */

[data-testid="stCameraInput"] div {

    box-shadow: none !important;
}

/* =========================================================
   HOVER EFFECT
========================================================= */

[data-testid="stCameraInput"]:hover {

    box-shadow:
        0 0 30px rgba(124,92,255,0.12);
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# FINAL FIX FOR CODE BLOCKS / WHITE CONTENT BOXES
# The issue:
# st.code() and markdown-generated code/pre blocks
# still use Streamlit's default light theme
# =========================================================

st.markdown("""
<style>

/* =========================================================
   ST.CODE() BLOCKS
========================================================= */

.stCodeBlock {

    background: #161922 !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    border-radius: 18px !important;
}

/* Code content */
.stCodeBlock * {

    background: transparent !important;

    color: white !important;

    -webkit-text-fill-color: white !important;
}

/* =========================================================
   PRE TAGS
========================================================= */

pre {

    background: #161922 !important;

    color: white !important;

    border-radius: 16px !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;

    padding: 16px !important;

    overflow-x: auto !important;
}

/* =========================================================
   CODE TAGS
========================================================= */

code {

    background:
        rgba(124,92,255,0.12) !important;

    color: white !important;

    border-radius: 8px !important;

    padding: 2px 6px !important;
}

/* =========================================================
   STREAMLIT MARKDOWN CODE FIX
========================================================= */

[data-testid="stMarkdownContainer"] pre {

    background: #161922 !important;

    color: white !important;
}

/* =========================================================
   OCR TEXT CONTAINER
========================================================= */

[data-testid="stExpander"] pre {

    background: #161922 !important;

    color: white !important;
}

/* =========================================================
   EXPANDER CONTENT
========================================================= */

[data-testid="stExpander"] {

    background:
        rgba(255,255,255,0.03) !important;

    border-radius: 18px !important;
}

/* =========================================================
   REMOVE WHITE FROM MARKDOWN HTML
========================================================= */

[data-testid="stMarkdownContainer"] div {

    background: transparent !important;
}

/* =========================================================
   FORCE TEXT WHITE
========================================================= */

[data-testid="stMarkdownContainer"] * {

    color: white !important;
}

/* =========================================================
   FIX YOUR CUSTOM HTML BOXES
========================================================= */

div[style*="background"] {

    color: white !important;
}

/* =========================================================
   REMOVE LIGHT BACKGROUND FROM GENERATED HTML
========================================================= */

div[style*="font-size"] {

    background: transparent !important;

    color: white !important;
}

/* =========================================================
   CUSTOM HEALTH EFFECTS BOX
========================================================= */

.health-box {

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.04),
            rgba(255,255,255,0.02)
        ) !important;

    border-left:
        4px solid #ff8c42 !important;

    border-radius: 18px !important;

    padding: 20px !important;

    color: white !important;
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# SIDEBAR
# =========================================================

if "lang" not in st.session_state:
    st.session_state["lang"] = "EN"

# use translated label
label = translations[st.session_state["lang"]]["language"]

st.sidebar.selectbox(
    label,
    lang_options,
    key="lang"
)

lang = st.session_state["lang"]
t = translations[lang]


st.sidebar.markdown(f"##  {t['scanner_title']}")

st.sidebar.markdown(f"### {t['instructions_title']}")

for i in t["instructions"]:
    st.sidebar.markdown(f"✔️ {i}")

st.sidebar.markdown("---")

st.sidebar.markdown(f"### {t['health_profile']}")

selected_conditions = st.sidebar.multiselect(
    t["choose_options"],
    [
        f"🩸 {t['diabetes']}",
        f"❤️ {t['heart']}",
        f"🧂 {t['hypertension']}",
        f"🫁 {t['asthma']}",
        f"🌿 {t['allergies']}",
        f"🧠 {t['kidney']}"
    ]
)



# =========================================================
# OCR
# =========================================================
@st.cache_resource
def load_ocr():
    return easyocr.Reader(['bg', 'en'], gpu=False)

def normalize(text: str) -> str:
    if not text:
        return ""

    text = text.lower()

    for c in "-.,:;()[]":
        text = text.replace(c, " ")

    return " ".join(text.split())

# =========================================================
# HERO
# =========================================================
st.markdown(f"""
<div class="hero">
    <h1> {t['scanner_title']}</h1>
    <p>{t['subtitle']}</p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# TABS
# =========================================================
tab1, tab2, tab3 = st.tabs(t["tabs"])

image_input = None
manual_text = ""
full_text = ""

with tab1:
    cam = st.camera_input("")

    if cam:
        image_input = cam

with tab2:
    uploaded = st.file_uploader(
        "Drag & drop image here",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        image_input = uploaded

with tab3:
    manual_text = st.text_area(
        "Paste ingredients here",
        height=200
    )

# =========================================================
# PROCESS IMAGE / OCR
# =========================================================
if image_input:

    img = Image.open(image_input).convert("RGB")
    img.thumbnail((1200, 1200))

    st.image(img, use_container_width=True)

    if st.button(t["analyze_btn"]):

        with st.spinner("🧠 AI scanning ingredients..."):

            progress = st.progress(0)

            for i in range(100):
                time.sleep(0.01)
                progress.progress(i + 1)

            reader = load_ocr()

            result = reader.readtext(
                np.array(img),
                detail=0,
                paragraph=True
            )

            full_text = normalize(" ".join(result))

            gc.collect()

elif manual_text:

    if st.button(t["analyze_btn"]):

        with st.spinner("🧠 AI analyzing ingredients..."):

            progress = st.progress(0)

            for i in range(100):
                time.sleep(0.005)
                progress.progress(i + 1)

            full_text = normalize(manual_text)

# =========================================================
# ANALYSIS
# =========================================================
if full_text:

    found = []

    for item in HARMFUL_INGREDIENTS:

        terms = [item["name"].lower()] + [
            alias.lower()
            for alias in item["aliases"]
        ]

        if any(term in full_text for term in terms):
            found.append(item)

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # NO HARMFUL INGREDIENTS
    # =====================================================
    if not found:

        st.markdown(f"""
        <div class="success-box">
            ✅ {t['no_found']}
        </div>
        """, unsafe_allow_html=True)

    # =====================================================
    # HARMFUL INGREDIENTS FOUND
    # =====================================================
    else:

        risk = min(len(found) * 12, 100)
        health_score = 100 - risk

        if risk < 30:
            status = "LOW"
            status_color = "#ffcc70"

        elif risk < 70:
            status = "MEDIUM"
            status_color = "#ff8c42"

        else:
            status = "HIGH"
            status_color = "#ff3b30"

        st.markdown(f"""
        <div class="ai-box">
        {t["ai_warning"]}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"## 🍎 {t['risk_index_title']}")

        # =================================================
        # CARDS
        # =================================================
        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(f"""
            <div class="glass-card">
                <h1>☣️</h1>
                <p>{t['ingredients']}</p>
                <h2>{len(found)}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="glass-card">
                <h1>⚠️</h1>
                <p>{t['risk_label']}</p>
                <h2 style="color:{status_color}">
                    {risk}%
                </h2>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="glass-card">
                <h1>🩺</h1>
                <p>Health Score</p>
                <h2>{health_score}/100</h2>
            </div>
            """, unsafe_allow_html=True)

        # =================================================
        # RISK BAR
        # =================================================
        st.markdown(f"""
        <div class="risk-wrapper">
            <div class="risk-bar" style="width:{risk}%"></div>
        </div>
        """, unsafe_allow_html=True)

        # =================================================
        # DETECTED CHIPS
        # =================================================
        chips = ""

        for ing in found:
            chips += f"""
            <span class="chip">{ing['name']}</span>
            """

        st.markdown(chips, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # =================================================
        # INGREDIENT DETAILS
        # =================================================
        st.markdown(f"## ☣️ {t['found_title']}")

        severity_colors = {
            "low": "#ffd166",
            "medium": "#ff8c42",
            "high": "#ff3b30"
        }

        for ing in found:

            severity = ing.get("severity", "medium")
            color = severity_colors.get(severity, "#ff8c42")

            with st.expander(f"⚠️ {ing['name']}"):
                st.markdown(f"### {t['health_effects']}")
                st.markdown(ing["bad_effects"][lang])

                eid = ing["id"].upper().strip()

                if eid in SUGGESTIONS:

                    st.markdown(f"""
                    <div class="ai-box">
                    {t['alternatives']}
                    </div>
                    """, unsafe_allow_html=True)

                    for alt in SUGGESTIONS[eid]["replace_with"][lang]:

                        st.markdown(f"""
                        <div style="
                            padding:12px;
                            border-radius:14px;
                            background:rgba(0,255,150,0.05);
                            border:1px solid rgba(0,255,150,0.15);
                            margin-bottom:10px;
                        ">
                            ✔️ {alt}
                        </div>
                        """, unsafe_allow_html=True)

    # =====================================================
    # OCR TEXT
    # =====================================================
    with st.expander(f"📝 {t['ocr_view']}"):

        st.markdown(f"""
<div class="health-box">

<div style="
word-break:break-word;
line-height:1.8;
font-size:15px;
color:white;
">
{full_text}
</div>

</div>
""", unsafe_allow_html=True)