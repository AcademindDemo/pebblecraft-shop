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


def test_storefront_checkout_shows_the_total(client):
    form = {"quantity": "1", "email": "noor.haddad@example.com", "card_token": "tok_test_visa"}

    response = client.post("/checkout/3", data=form)

    assert response.status_code == 200
    assert "$36.95" in response.text
