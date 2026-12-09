from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.templating import Jinja2Templates

from api import catalog, orders
from api.db import Db
from api.payments import PaymentError, Payments
from api.pricing import GIFT_MESSAGE_MAX_LENGTH, GIFT_WRAP_CENTS, format_cents

HERE = Path(__file__).resolve().parent
STATIC = HERE / "static"

templates = Jinja2Templates(directory=HERE / "templates")
templates.env.filters["cents"] = format_cents
templates.env.globals["GIFT_WRAP_CENTS"] = GIFT_WRAP_CENTS
templates.env.globals["GIFT_MESSAGE_MAX_LENGTH"] = GIFT_MESSAGE_MAX_LENGTH

router = APIRouter()


@router.get("/")
def mug_list(request: Request, conn: Db, material: str | None = None):
    mugs = catalog.list_mugs(conn, material)
    return templates.TemplateResponse(request, "mugs.html", {"mugs": mugs, "material": material})


@router.get("/checkout/{mug_id}")
def checkout_form(request: Request, mug_id: int, conn: Db):
    try:
        mug = catalog.get_mug(conn, mug_id)
    except catalog.UnknownMug:
        raise HTTPException(status_code=404, detail="Mug not found")
    return templates.TemplateResponse(
        request, "checkout.html", {"mug": mug, "error": None, "form": {}}
    )


@router.post("/checkout/{mug_id}")
def checkout_submit(
    request: Request,
    mug_id: int,
    quantity: Annotated[int, Form(ge=1, le=20)],
    email: Annotated[str, Form()],
    card_token: Annotated[str, Form()],
    conn: Db,
    payments: Payments,
    notes: Annotated[str, Form(max_length=500)] = "",
    gift_wrap: Annotated[bool, Form()] = False,
    gift_message: Annotated[str, Form(max_length=GIFT_MESSAGE_MAX_LENGTH)] = "",
):
    try:
        mug = catalog.get_mug(conn, mug_id)
        order = orders.place_order(
            conn,
            payments,
            email=email,
            card_token=card_token,
            items=[(mug_id, quantity)],
            notes=notes,
            gift_wrap=gift_wrap,
            gift_message=gift_message,
        )
    except catalog.UnknownMug:
        raise HTTPException(status_code=404, detail="Mug not found")
    except PaymentError as error:
        return templates.TemplateResponse(
            request,
            "checkout.html",
            {
                "mug": mug,
                "error": str(error),
                "form": {
                    "quantity": quantity,
                    "email": email,
                    "notes": notes,
                    "gift_wrap": gift_wrap,
                    "gift_message": gift_message,
                },
            },
            status_code=402,
        )
    return templates.TemplateResponse(request, "confirmation.html", {"order": order})
