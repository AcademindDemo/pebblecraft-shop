import os
from typing import Annotated

import httpx
from fastapi import Depends, Request


class PaymentError(Exception):
    pass


class PaymentsClient:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key

    def charge(self, amount_cents: int, card_token: str, description: str) -> str:
        response = httpx.post(
            f"{self.base_url}/v1/charges",
            json={
                "amount": amount_cents,
                "currency": "usd",
                "source": card_token,
                "description": description,
            },
            headers={"Authorization": f"Bearer {self.api_key}"},
            timeout=10,
        )
        if response.status_code != 201:
            raise PaymentError(response.json().get("message", "Payment failed"))
        return response.json()["id"]


def from_env() -> PaymentsClient:
    return PaymentsClient(
        os.environ.get("PAYMENTS_URL", "https://payments.pebblecraftdev.com"),
        os.environ["PAYMENTS_API_KEY"],
    )


def get_payments(request: Request) -> PaymentsClient:
    return request.app.state.payments


Payments = Annotated[PaymentsClient, Depends(get_payments)]
