from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["delivery"])

@router.get("/api/delivery")
@router.get("/api/orders")
def get_orders():
    return load().get("orders", [])

@router.post("/api/delivery")
@router.post("/api/orders")
async def add_order(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "medicine": str(d.get("medicine","")),
            "name": str(d.get("name","")), "phone": clean_phone(d.get("phone")),
            "address": str(d.get("address","")), "status": "new",
            "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("orders", []).append(item); save(db)
    return {"ok": True, "success": True, "order": item}

@router.post("/api/delivery/{oid}/status")
async def set_order_status(oid: str, req: Request):
    d = await body(req)
    with LOCK:
        db = load()
        for o in db.get("orders", []):
            if str(o.get("id")) == oid:
                o["status"] = str(d.get("status","new"))
        save(db)
    return {"ok": True}
