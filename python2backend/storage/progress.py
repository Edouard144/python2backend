from contextlib import closing

from python2backend.storage.database import connect

STATUSES = ("not_started", "learning", "practised", "completed", "needs_revision")


def set_status(topic_id: str, status: str) -> None:
    if status not in STATUSES:
        raise ValueError(f"Invalid status: {status}")
    with closing(connect()) as conn, conn:
        conn.execute(
            """
            INSERT INTO progress (topic_id, status) VALUES (?, ?)
            ON CONFLICT(topic_id) DO UPDATE SET
                status = excluded.status,
                updated_at = CURRENT_TIMESTAMP
            """,
            (topic_id, status),
        )


def get_status(topic_id: str) -> str:
    with closing(connect()) as conn:
        row = conn.execute(
            "SELECT status FROM progress WHERE topic_id = ?", (topic_id,)
        ).fetchone()
    return row[0] if row else "not_started"


def all_statuses() -> dict:
    with closing(connect()) as conn:
        rows = conn.execute("SELECT topic_id, status FROM progress").fetchall()
    return dict(rows)
