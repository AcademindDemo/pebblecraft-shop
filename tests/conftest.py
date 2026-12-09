import pytest
from fastapi.testclient import TestClient

from api import db
from api.app import create_app
from api.payments import PaymentError


class FakePayments:
    def __init__(self):
        self.charges = []
        self.decline = False

    def charge(self, amount_cents: int, card_token: str, description: str) -> str:
        if self.decline:
            raise PaymentError("Your card was declined")
        self.charges.append(
            {"amount_cents": amount_cents, "card_token": card_token, "description": description}
        )
        return f"ch_test_{len(self.charges)}"


@pytest.fixture
def fake_payments():
    return FakePayments()


@pytest.fixture
def conn(tmp_path):
    return db.connect(str(tmp_path / "shop.db"))


@pytest.fixture
def client(tmp_path, fake_payments):
    app = create_app(database=str(tmp_path / "shop.db"), payments_client=fake_payments)
    return TestClient(app)
