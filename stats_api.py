from fastapi import APIRouter
from database import load
import time
router = APIRouter(tags=["stats"])

@router.get("/api/stats")
def stats():
    db = load()
    today = int(time.time()) - 86400
    def today_count(key):
        return len([x for x in db.get(key,[]) if x.get("created_at",0) >= today])
    return {"ok": True,
            "clinics": len(db.get("clinics",[])),
            "pharmacies": len(db.get("pharmacies",[])),
            "bookings": len(db.get("bookings",[])),
            "users": len(db.get("users",[])),
            "orders": len(db.get("orders",[])),
            "today_bookings": today_count("bookings"),
            "today_orders": today_count("orders"),
            "today_users": today_count("users")}
