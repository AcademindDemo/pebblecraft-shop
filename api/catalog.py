import sqlite3


class UnknownMug(Exception):
    pass


def list_mugs(conn: sqlite3.Connection, material: str | None = None) -> list[dict]:
    if material:
        rows = conn.execute("SELECT * FROM mugs WHERE material = ? ORDER BY id", (material,))
    else:
        rows = conn.execute("SELECT * FROM mugs ORDER BY id")
    return [dict(row) for row in rows]


def get_mug(conn: sqlite3.Connection, mug_id: int) -> dict:
    row = conn.execute("SELECT * FROM mugs WHERE id = ?", (mug_id,)).fetchone()
    if row is None:
        raise UnknownMug(mug_id)
    return dict(row)
