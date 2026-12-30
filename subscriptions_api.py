from fastapi import APIRouter, Request
from database import load, save, LOCK
from clinics_api import body
import time, uuid
router = APIRouter(tags=["subscriptions"])
PLANS = {"start": 99, "pro": 599, "business": 2999, "premium": 4999}

@router.get("/api/plans")
@router.get("/api/subscriptions/plans")
def plans():
    return {"ok": True, "plans": [{"name": k, "price": v} for k, v in PLANS.items()]}

@router.get("/api/subscriptions")
def get_subscriptions():
    return load().get("subscriptions", [])

@router.post("/api/subscriptions")
@router.post("/api/subscribe")
async def subscribe(req: Request):
    d = await body(req)
    plan = str(d.get("plan", "start")).lower()
    if plan not in PLANS: plan = "start"
    item = {"id": uuid.uuid4().hex[:12], "clinic_id": str(d.get("clinic_id", "")),
            "plan": plan, "price": PLANS[plan], "status": "active",
            "started_at": int(time.time()),
            "ends_at": int(time.time()) + 30 * 86400}
    with LOCK:
        db = load(); db.setdefault("subscriptions", []).append(item); save(db)
    return {"ok": True, "success": True, "subscription": item}
