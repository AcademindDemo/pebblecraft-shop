import sqlite3

from api import catalog, pricing
from api.payments import PaymentsClient


def place_order(
    conn: sqlite3.Connection,
    payments: PaymentsClient,
    email: str,
    card_token: str,
    items: list[tuple[int, int]],
    notes: str = "",
    gift_wrap: bool = False,
    gift_message: str = "",
) -> dict:
    lines = []
    for mug_id, quantity in items:
        mug = catalog.get_mug(conn, mug_id)
        lines.append(
            {
                "mug_id": mug_id,
                "name": mug["name"],
                "quantity": quantity,
                "unit_price_cents": mug["price_cents"],
            }
        )

    subtotal = pricing.subtotal_cents(lines)
    shipping = pricing.shipping_cents(subtotal)
    gift_wrap_cents = pricing.GIFT_WRAP_CENTS if gift_wrap else 0
    gift_message = gift_message if gift_wrap else ""
    total = subtotal + shipping + gift_wrap_cents
    charge_id = payments.charge(total, card_token, f"Pebblecraft order for {email}")

    cursor = conn.execute(
        "INSERT INTO orders (email, subtotal_cents, shipping_cents, total_cents, charge_id, notes,"
        " gift_wrap_cents, gift_message) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (email, subtotal, shipping, total, charge_id, notes, gift_wrap_cents, gift_message),
    )
    order_id = cursor.lastrowid
    conn.executemany(
        "INSERT INTO order_items (order_id, mug_id, quantity, unit_price_cents) VALUES (?, ?, ?, ?)",
        [(order_id, line["mug_id"], line["quantity"], line["unit_price_cents"]) for line in lines],
    )
    conn.commit()
    return {
        "id": order_id,
        "lines": lines,
        "subtotal_cents": subtotal,
        "shipping_cents": shipping,
        "total_cents": total,
        "notes": notes,
        "gift_wrap_cents": gift_wrap_cents,
        "gift_message": gift_message,
    }
