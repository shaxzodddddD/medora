from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["lab"])

@router.get("/api/lab")
@router.get("/api/lab/results")
def get_results(phone: str = ""):
    items = load().get("lab_results", [])
    if phone:
        items = [r for r in items if r.get("phone") == clean_phone(phone)]
    return items

@router.post("/api/lab")
@router.post("/api/lab/results")
async def add_result(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "patient": str(d.get("patient", "")),
            "phone": clean_phone(d.get("phone")), "test": str(d.get("test", "")),
            "result": str(d.get("result", "")), "norm": str(d.get("norm", "")),
            "status": "ready", "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("lab_results", []).append(item); save(db)
    return {"ok": True, "success": True, "result": item}
