from fastapi import APIRouter, Request
from database import load, save, LOCK
from clinics_api import body
import time, uuid, random, string
router = APIRouter(tags=["coupons"])

@router.get("/api/coupons")
def get_coupons():
    return load().get("coupons", [])

@router.post("/api/coupons")
async def create_coupon(req: Request):
    d = await body(req)
    code = str(d.get("code") or "".join(random.choices(string.ascii_uppercase+string.digits, k=6)))
    try: percent = max(1, min(90, int(d.get("percent") or 10)))
    except Exception: percent = 10
    item = {"id": uuid.uuid4().hex[:12], "code": code.upper(), "percent": percent,
            "used": False, "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("coupons", []).append(item); save(db)
    return {"ok": True, "success": True, "coupon": item}

@router.post("/api/coupons/check")
async def check_coupon(req: Request):
    d = await body(req)
    code = str(d.get("code","")).upper()
    for c in load().get("coupons", []):
        if c.get("code") == code and not c.get("used"):
            return {"ok": True, "valid": True, "percent": c.get("percent",0)}
    return {"ok": True, "valid": False, "percent": 0}
