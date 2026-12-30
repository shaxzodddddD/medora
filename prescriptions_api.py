from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["prescriptions"])

@router.get("/api/prescriptions")
def get_prescriptions(phone: str = ""):
    items = load().get("prescriptions", [])
    if phone:
        items = [p for p in items if p.get("phone") == clean_phone(phone)]
    return items

@router.post("/api/prescriptions")
async def add_prescription(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "doctor": str(d.get("doctor", "")),
            "patient": str(d.get("patient", "")), "phone": clean_phone(d.get("phone")),
            "medicine": str(d.get("medicine", "")), "dose": str(d.get("dose", "")),
            "days": str(d.get("days", "")), "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("prescriptions", []).append(item); save(db)
    return {"ok": True, "success": True, "prescription": item}
