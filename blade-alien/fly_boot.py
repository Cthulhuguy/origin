"""Create the SQLite tables Fly needs before gunicorn imports app.py."""
import os
import sqlite3
from pathlib import Path

data = Path(os.environ.get("TABLE_LEDGER_DATA") or "/data")
uploads = Path(os.environ.get("TABLE_LEDGER_UPLOADS") or str(data / "uploads"))
data.mkdir(parents=True, exist_ok=True)
uploads.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(data / "table_ledger.db")
conn.executescript(
    """
    CREATE TABLE IF NOT EXISTS characters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        game TEXT NOT NULL,
        char_type TEXT NOT NULL DEFAULT 'PC',
        notes TEXT DEFAULT '',
        career TEXT DEFAULT '',
        health TEXT DEFAULT '',
        stress TEXT DEFAULT '',
        sheet TEXT DEFAULT '{}',
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS campaigns (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        game TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        game TEXT NOT NULL,
        campaign_id INTEGER,
        recap TEXT DEFAULT '',
        growth_notes TEXT DEFAULT '',
        map_file TEXT,
        art_file TEXT,
        map_caption TEXT DEFAULT '',
        art_caption TEXT DEFAULT '',
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS session_characters (
        session_id INTEGER NOT NULL,
        character_id INTEGER NOT NULL,
        PRIMARY KEY (session_id, character_id)
    );
    CREATE TABLE IF NOT EXISTS session_images (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id INTEGER NOT NULL,
        filename TEXT NOT NULL,
        caption TEXT DEFAULT '',
        sort_order INTEGER NOT NULL DEFAULT 0
    );
    CREATE TABLE IF NOT EXISTS media (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        game TEXT NOT NULL,
        media_type TEXT NOT NULL,
        title TEXT NOT NULL,
        url TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS stories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        game TEXT NOT NULL,
        title TEXT NOT NULL,
        body TEXT DEFAULT '',
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS play_tables (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        invite_code TEXT NOT NULL UNIQUE,
        created_by INTEGER NOT NULL,
        created_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS play_members (
        table_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        role TEXT NOT NULL DEFAULT 'player',
        PRIMARY KEY (table_id, user_id)
    );
    """
)
conn.commit()
conn.close()
print("fly_boot: database ready at", data / "table_ledger.db", flush=True)
