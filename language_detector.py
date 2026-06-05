from langdetect import detect

LANGUAGE_MAP = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu",
    "or": "Odia"
}

def detect_language(text):
    try:
        lang_code = detect(text)
        return LANGUAGE_MAP.get(lang_code, lang_code)
    except Exception:
        return "Unknown"