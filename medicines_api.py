from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_price
from clinics_api import body
import time, uuid
router = APIRouter(tags=["medicines"])

@router.get("/api/medicines")
def get_medicines(q: str = ""):
    items = load().get("medicines", [])
    if q:
        items = [m for m in items if q.lower() in str(m.get("name", "")).lower()]
    return items

@router.post("/api/medicines")
async def add_medicine(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "name": str(d.get("name", "")),
            "pharmacy_id": str(d.get("pharmacy_id", "")),
            "price": clean_price(d.get("price")),
            "in_stock": True, "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("medicines", []).append(item); save(db)
    return {"ok": True, "success": True, "medicine": item}
