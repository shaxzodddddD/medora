from fastapi import APIRouter, Request
from database import load, save, LOCK
from clinics_api import body
router = APIRouter(tags=["schedule"])
DEFAULT = {"open": "09:00", "close": "21:00", "days": "Du-Yak"}

@router.get("/api/schedule")
def get_schedule(clinic_id: str = ""):
    items = load().get("schedules", {})
    if clinic_id:
        return {"ok": True, "schedule": items.get(clinic_id, DEFAULT)}
    return {"ok": True, "schedules": items}

@router.post("/api/schedule")
async def set_schedule(req: Request):
    d = await body(req)
    clinic_id = str(d.get("clinic_id", ""))
    item = {"open": str(d.get("open", "09:00")),
            "close": str(d.get("close", "21:00")),
            "days": str(d.get("days", "Du-Yak"))}
    with LOCK:
        db = load()
        db.setdefault("schedules", {})[clinic_id] = item
        save(db)
    return {"ok": True, "success": True, "schedule": item}
