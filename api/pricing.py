FREE_SHIPPING_FROM_CENTS = 5000
SHIPPING_CENTS = 495
GIFT_WRAP_CENTS = 500
GIFT_MESSAGE_MAX_LENGTH = 200


def subtotal_cents(lines: list[dict]) -> int:
    return sum(line["unit_price_cents"] * line["quantity"] for line in lines)


def shipping_cents(subtotal: int) -> int:
    return 0 if subtotal >= FREE_SHIPPING_FROM_CENTS else SHIPPING_CENTS


def format_cents(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"
