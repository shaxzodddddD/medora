from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["reminders"])

@router.get("/api/reminders")
def get_reminders(phone: str = ""):
    items = load().get("reminders", [])
    if phone:
        items = [r for r in items if r.get("phone") == clean_phone(phone)]
    return items

@router.post("/api/reminders")
async def add_reminder(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "phone": clean_phone(d.get("phone")),
            "text": str(d.get("text", "Qabul vaqtingiz yaqinlashdi")),
            "date": str(d.get("date", "")), "time": str(d.get("time", "")),
            "sent": False, "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("reminders", []).append(item); save(db)
    return {"ok": True, "success": True, "reminder": item}
