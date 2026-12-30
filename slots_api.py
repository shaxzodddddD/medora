from fastapi import APIRouter
from database import load
router = APIRouter(tags=["slots"])
ALL_SLOTS = ["09:00","09:30","10:00","10:30","11:00","11:30","12:00",
             "14:00","14:30","15:00","15:30","16:00","16:30","17:00","17:30","18:00"]

@router.get("/api/slots")
@router.get("/api/free-slots")
def free_slots(clinic_id: str = "", date: str = ""):
    bookings = load().get("bookings", [])
    busy = [str(b.get("time", "")) for b in bookings
            if str(b.get("clinic_id", "")) == clinic_id
            and str(b.get("date", "")) == date]
    free = [s for s in ALL_SLOTS if s not in busy]
    return {"ok": True, "date": date, "free": free, "busy": busy}
