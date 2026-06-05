from language_detector import detect_language
from deep_translator import GoogleTranslator

def translate_text(text):

    detected = detect_language(text)

    try:

        english = GoogleTranslator(
            source='auto',
            target='en'
        ).translate(text)

        hindi = GoogleTranslator(
            source='auto',
            target='hi'
        ).translate(text)

        telugu = GoogleTranslator(
            source='auto',
            target='te'
        ).translate(text)

        odia = GoogleTranslator(
            source='auto',
            target='or'
        ).translate(text)

    except Exception as e:

        english = str(e)
        hindi = str(e)
        telugu = str(e)
        odia = str(e)

    return {
        "source_language": detected,
        "english": english,
        "hindi": hindi,
        "telugu": telugu,
        "odia": odia
    }