from tests.factories import checkout_payload, make_order


def test_adds_shipping_below_fifty_dollars(client, fake_payments):
    response = client.post("/api/checkout", json=checkout_payload())

    assert response.status_code == 201
    assert response.json()["total_cents"] == 2499 + 495
    assert fake_payments.charges[0]["amount_cents"] == 2994


def test_ships_free_from_fifty_dollars(client):
    payload = checkout_payload(items=[{"mug_id": 1, "quantity": 2}, {"mug_id": 4, "quantity": 1}])

    response = client.post("/api/checkout", json=payload)

    assert response.json()["shipping_cents"] == 0
    assert response.json()["total_cents"] == 2 * 2499 + 1650


def test_saves_order_notes(conn, fake_payments):
    order = make_order(conn, fake_payments, notes="Please leave it at the back door")

    saved = conn.execute("SELECT notes FROM orders WHERE id = ?", (order["id"],)).fetchone()
    assert saved["notes"] == "Please leave it at the back door"


def test_unknown_mug_is_404(client, fake_payments):
    response = client.post(
        "/api/checkout", json=checkout_payload(items=[{"mug_id": 99, "quantity": 1}])
    )

    assert response.status_code == 404
    assert fake_payments.charges == []


def test_declined_card_is_402(client, fake_payments):
    fake_payments.decline = True

    response = client.post("/api/checkout", json=checkout_payload())

    assert response.status_code == 402
    assert response.json()["detail"] == "Your card was declined"


def test_gift_wrap_adds_five_dollars(client, fake_payments):
    response = client.post("/api/checkout", json=checkout_payload(gift_wrap=True))

    assert response.status_code == 201
    assert response.json()["gift_wrap_cents"] == 500
    assert response.json()["total_cents"] == 2499 + 495 + 500
    assert fake_payments.charges[0]["amount_cents"] == 2499 + 495 + 500


def test_gift_wrap_does_not_count_toward_free_shipping(client):
    # 2 x 1650 = 3300 subtotal; with wrap 3800, still below $50, so shipping applies
    payload = checkout_payload(items=[{"mug_id": 4, "quantity": 2}], gift_wrap=True)

    response = client.post("/api/checkout", json=payload)

    assert response.json()["shipping_cents"] == 495
    assert response.json()["total_cents"] == 3300 + 495 + 500


def test_gift_wrap_with_free_shipping(client):
    payload = checkout_payload(
        items=[{"mug_id": 1, "quantity": 2}, {"mug_id": 4, "quantity": 1}], gift_wrap=True
    )

    response = client.post("/api/checkout", json=payload)

    assert response.json()["shipping_cents"] == 0
    assert response.json()["total_cents"] == 2 * 2499 + 1650 + 500


def test_no_gift_wrap_by_default(client):
    response = client.post("/api/checkout", json=checkout_payload())

    assert response.json()["gift_wrap_cents"] == 0
    assert response.json()["gift_message"] == ""


def test_saves_gift_message(conn, fake_payments):
    order = make_order(conn, fake_payments, gift_wrap=True, gift_message="Happy birthday!")

    saved = conn.execute(
        "SELECT gift_wrap_cents, gift_message FROM orders WHERE id = ?", (order["id"],)
    ).fetchone()
    assert saved["gift_wrap_cents"] == 500
    assert saved["gift_message"] == "Happy birthday!"


def test_gift_message_without_wrap_is_dropped(conn, fake_payments):
    order = make_order(conn, fake_payments, gift_message="Happy birthday!")

    saved = conn.execute(
        "SELECT gift_wrap_cents, gift_message FROM orders WHERE id = ?", (order["id"],)
    ).fetchone()
    assert saved["gift_wrap_cents"] == 0
    assert saved["gift_message"] == ""


def test_gift_message_over_200_characters_is_422(client, fake_payments):
    payload = checkout_payload(gift_wrap=True, gift_message="x" * 201)

    response = client.post("/api/checkout", json=payload)

    assert response.status_code == 422
    assert fake_payments.charges == []


def test_declined_card_with_gift_wrap_stores_no_order(client, conn, fake_payments):
    fake_payments.decline = True

    response = client.post("/api/checkout", json=checkout_payload(gift_wrap=True))

    assert response.status_code == 402
    assert conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 0


def test_storefront_form_offers_gift_wrap(client):
    response = client.get("/checkout/3")

    assert 'name="gift_wrap"' in response.text
    assert "+$5.00" in response.text
    assert 'name="gift_message"' in response.text


def test_storefront_gift_wrap_shows_line_and_total(client):
    form = {
        "quantity": "1",
        "email": "noor.haddad@example.com",
        "card_token": "tok_test_visa",
        "gift_wrap": "on",
        "gift_message": "Enjoy!",
    }

    response = client.post("/checkout/3", data=form)

    assert response.status_code == 200
    assert "Gift wrap" in response.text
    assert "$41.95" in response.text
    assert "Enjoy!" in response.text


def test_storefront_escapes_gift_message(client):
    form = {
        "quantity": "1",
        "email": "noor.haddad@example.com",
        "card_token": "tok_test_visa",
        "gift_wrap": "on",
        "gift_message": "<script>alert(1)</script>",
    }

    response = client.post("/checkout/3", data=form)

    assert "<script>alert(1)</script>" not in response.text
    assert "&lt;script&gt;" in response.text


def test_storefront_declined_card_keeps_gift_wrap_choices(client, fake_payments):
    fake_payments.decline = True
    form = {
        "quantity": "1",
        "email": "noor.haddad@example.com",
        "card_token": "tok_test_visa",
        "gift_wrap": "on",
        "gift_message": "Enjoy!",
    }

    response = client.post("/checkout/3", data=form)

    assert response.status_code == 402
    assert "checked" in response.text
    assert "Enjoy!" in response.text


def test_storefront_checkout_shows_the_total(client):
    form = {"quantity": "1", "email": "noor.haddad@example.com", "card_token": "tok_test_visa"}

    response = client.post("/checkout/3", data=form)

    assert response.status_code == 200
    assert "$36.95" in response.text
