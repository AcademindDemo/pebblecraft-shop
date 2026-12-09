from fastapi import APIRouter, HTTPException

from api import catalog
from api.db import Db

router = APIRouter()


@router.get("/mugs")
def list_mugs(conn: Db, material: str | None = None) -> list[dict]:
    return catalog.list_mugs(conn, material)


@router.get("/mugs/{mug_id}")
def get_mug(mug_id: int, conn: Db) -> dict:
    try:
        return catalog.get_mug(conn, mug_id)
    except catalog.UnknownMug:
        raise HTTPException(status_code=404, detail="Mug not found")
