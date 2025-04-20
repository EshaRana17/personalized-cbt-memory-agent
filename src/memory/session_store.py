"""SQLite-backed session store for CBT agent memory."""

from __future__ import annotations
import json
import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent.parent.parent / "sessions.db"


def _get_conn():
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("""CREATE TABLE IF NOT EXISTS sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT, session_number INTEGER,
        distortions TEXT, techniques TEXT,
        mood_before INTEGER, mood_after INTEGER,
        timestamp TEXT)""")
    conn.commit()
    return conn


def save_session(user_id: str, session_number: int, distortions: list, techniques: list,
                 mood_before: int, mood_after: int):
    conn = _get_conn()
    conn.execute("INSERT INTO sessions VALUES (NULL,?,?,?,?,?,?,?)",
                 (user_id, session_number, json.dumps(distortions), json.dumps(techniques),
                  mood_before, mood_after, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()


def load_history(user_id: str, last_n: int = 5) -> list[dict]:
    conn = _get_conn()
    rows = conn.execute(
        "SELECT session_number,distortions,techniques,mood_before,mood_after,timestamp FROM sessions "
        "WHERE user_id=? ORDER BY session_number DESC LIMIT ?", (user_id, last_n)).fetchall()
    conn.close()
    return [{"session": r[0], "distortions": json.loads(r[1]), "techniques": json.loads(r[2]),
             "mood_before": r[3], "mood_after": r[4], "timestamp": r[5]} for r in rows]


def get_distortion_frequency(user_id: str) -> dict:
    history = load_history(user_id, last_n=20)
    freq: dict = {}
    for s in history:
        for d in s["distortions"]:
            freq[d] = freq.get(d, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: x[1], reverse=True))
