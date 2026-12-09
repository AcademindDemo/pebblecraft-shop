def test_lists_every_mug(client):
    response = client.get("/api/mugs")

    assert response.status_code == 200
    assert len(response.json()) == 6


def test_filters_mugs_by_material(client):
    response = client.get("/api/mugs", params={"material": "stoneware"})

    assert {mug["name"] for mug in response.json()} == {
        "Riverstone Mug",
        "Fern Mug",
        "Oat Latte Mug",
        "Pebble Travel Tumbler",
    }


def test_unknown_mug_is_404(client):
    assert client.get("/api/mugs/99").status_code == 404


def test_storefront_shows_prices_in_dollars(client):
    response = client.get("/")

    assert "Riverstone Mug" in response.text
    assert "$24.99" in response.text
