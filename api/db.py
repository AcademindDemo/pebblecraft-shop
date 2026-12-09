import sqlite3
from pathlib import Path
from typing import Annotated

from fastapi import Depends, Request

MIGRATIONS = Path(__file__).resolve().parent.parent / "migrations"


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name TEXT PRIMARY KEY)")
    applied = {row["name"] for row in conn.execute("SELECT name FROM schema_migrations")}
    for migration in sorted(MIGRATIONS.glob("*.sql")):
        if migration.name not in applied:
            conn.executescript(migration.read_text())
            conn.execute("INSERT INTO schema_migrations (name) VALUES (?)", (migration.name,))
    conn.commit()
    return conn


def get_db(request: Request) -> sqlite3.Connection:
    return request.app.state.db


Db = Annotated[sqlite3.Connection, Depends(get_db)]
