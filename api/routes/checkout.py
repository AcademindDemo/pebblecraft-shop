from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from api import catalog, orders
from api.db import Db
from api.payments import PaymentError, Payments

router = APIRouter()


class Item(BaseModel):
    mug_id: int
    quantity: int = Field(ge=1, le=20)


class CheckoutIn(BaseModel):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    card_token: str
    items: list[Item] = Field(min_length=1)
    notes: str = Field("", max_length=500)


@router.post("/checkout", status_code=201)
def checkout(
    body: CheckoutIn,
    conn: Db,
    payments: Payments,
) -> dict:
    try:
        return orders.place_order(
            conn,
            payments,
            email=body.email,
            card_token=body.card_token,
            items=[(item.mug_id, item.quantity) for item in body.items],
            notes=body.notes,
        )
    except catalog.UnknownMug:
        raise HTTPException(status_code=404, detail="Mug not found")
    except PaymentError as error:
        raise HTTPException(status_code=402, detail=str(error))
