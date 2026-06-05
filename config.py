from pathlib import Path

BASE_DIR = Path(__file__).parent

DATABASE_PATH = BASE_DIR / "database" / "translations.db"

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu",
    "or": "Odia"
}