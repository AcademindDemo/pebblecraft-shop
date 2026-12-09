from api import orders

CUSTOMER_EMAIL = "noor.haddad@example.com"
CARD_TOKEN = "tok_test_visa"


def checkout_payload(**overrides) -> dict:
    payload = {
        "email": CUSTOMER_EMAIL,
        "card_token": CARD_TOKEN,
        "items": [{"mug_id": 1, "quantity": 1}],
    }
    return payload | overrides


def make_order(conn, payments, **overrides) -> dict:
    fields = {"email": CUSTOMER_EMAIL, "card_token": CARD_TOKEN, "items": [(1, 1)]} | overrides
    return orders.place_order(conn, payments, **fields)
