from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import normalize
from clinics_api import body
import time, uuid
router = APIRouter(tags=["doctors"])

@router.get("/api/doctors")
def get_doctors(clinic_id: str = ""):
    items = load().get("doctors", [])
    if clinic_id:
        items = [d for d in items if str(d.get("clinic_id")) == clinic_id]
    return items

@router.post("/api/doctors")
@router.post("/api/add-doctor")
async def add_doctor(req: Request):
    d = normalize(await body(req), "Shifokor")
    item = {"id": uuid.uuid4().hex[:12], "name": d["name"],
            "specialty": str(d.get("specialty", "")),
            "clinic_id": str(d.get("clinic_id", "")),
            "phone": d.get("phone", ""), "experience": str(d.get("experience", "")),
            "price": d.get("price", 0), "rating": 5.0,
            "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("doctors", []).append(item); save(db)
    return {"ok": True, "success": True, "doctor": item}
