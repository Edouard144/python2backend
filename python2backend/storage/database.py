import os
import sqlite3
from pathlib import Path


def db_path() -> Path:
    """Return the progress database path, creating its folder if needed."""
    home = Path(os.environ.get("PYTHON2BACKEND_HOME", Path.home() / ".python2backend"))
    home.mkdir(parents=True, exist_ok=True)
    return home / "progress.db"


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(db_path())
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS progress (
            topic_id TEXT PRIMARY KEY,
            status TEXT NOT NULL,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    return conn
