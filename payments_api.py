from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_price
from clinics_api import body
import time, uuid
router = APIRouter(tags=["payments"])
COMMISSION = 0.20

@router.get("/api/payments")
def get_payments():
    return load().get("payments", [])

@router.post("/api/payments")
@router.post("/api/pay")
async def add_payment(req: Request):
    d = await body(req)
    amount = clean_price(d.get("amount") or d.get("price"))
    commission = int(amount * COMMISSION)
    item = {"id": uuid.uuid4().hex[:12], "clinic_id": str(d.get("clinic_id","")),
            "amount": amount, "commission": commission,
            "clinic_amount": amount - commission,
            "method": str(d.get("method","card")), "status": "paid",
            "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("payments", []).append(item); save(db)
    return {"ok": True, "success": True, "payment": item}

@router.get("/api/payments/summary")
def summary():
    items = load().get("payments", [])
    return {"ok": True, "count": len(items),
            "total": sum(i.get("amount",0) for i in items),
            "commission": sum(i.get("commission",0) for i in items)}
