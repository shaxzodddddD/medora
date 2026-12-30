from fastapi import APIRouter, Request
from database import load, add_item
from schemas import normalize
from clinics_api import body
router = APIRouter(tags=["pharmacies", "bookings"])

@router.get("/api/pharmacies")
def get_ph(): return load()["pharmacies"]

@router.post("/api/pharmacies")
@router.post("/api/pharmacy")
@router.post("/api/add-pharmacy")
@router.post("/api/register-pharmacy")
async def add_ph(req: Request):
    item = add_item("pharmacies", normalize(await body(req), "Yangi dorixona"))
    return {"ok": True, "success": True, "pharmacy": item}

@router.get("/api/bookings")
def get_bk(): return load()["bookings"]

@router.post("/api/bookings")
@router.post("/api/booking")
@router.post("/api/appointments")
async def add_bk(req: Request):
    item = add_item("bookings", normalize(await body(req), "Yozilish"))
    return {"ok": True, "success": True, "booking": item}
