import os

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from api import db, payments
from api.routes import checkout, mugs
from web import pages


def create_app(
    database: str | None = None, payments_client: payments.PaymentsClient | None = None
) -> FastAPI:
    app = FastAPI(title="Pebblecraft Shop")
    app.state.db = db.connect(database or os.environ.get("PEBBLECRAFT_DB", "pebblecraft.db"))
    app.state.payments = payments_client or payments.from_env()
    app.include_router(mugs.router, prefix="/api")
    app.include_router(checkout.router, prefix="/api")
    app.include_router(pages.router)
    app.mount("/static", StaticFiles(directory=pages.STATIC), name="static")
    return app
