import sqlite3
from config import DATABASE_PATH

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def initialize_database():

    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS translations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source_text TEXT NOT NULL,
        source_language TEXT NOT NULL,
        english_translation TEXT,
        hindi_translation TEXT,
        telugu_translation TEXT,
        odia_translation TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def save_translation(
        source_text,
        source_language,
        english,
        hindi,
        telugu,
        odia):

    conn = get_connection()

    conn.execute("""
    INSERT INTO translations(
        source_text,
        source_language,
        english_translation,
        hindi_translation,
        telugu_translation,
        odia_translation
    )
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        source_text,
        source_language,
        english,
        hindi,
        telugu,
        odia
    ))

    conn.commit()
    conn.close()