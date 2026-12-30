from fastapi import APIRouter
from database import load
from schemas import clean_phone
router = APIRouter(tags=["history"])

@router.get("/api/history")
def history(phone: str = ""):
    phone = clean_phone(phone)
    db = load()
    def mine(key):
        return [x for x in db.get(key, []) if x.get("phone") == phone]
    return {"ok": True,
            "bookings": mine("bookings"),
            "prescriptions": mine("prescriptions"),
            "lab_results": mine("lab_results"),
            "orders": mine("orders"),
            "favorites": mine("favorites")}
