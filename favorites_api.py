from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["favorites"])

@router.get("/api/favorites")
def get_favorites(phone: str = ""):
    items = load().get("favorites", [])
    if phone:
        items = [f for f in items if f.get("phone") == clean_phone(phone)]
    return items

@router.post("/api/favorites")
async def add_favorite(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    clinic_id = str(d.get("clinic_id", ""))
    with LOCK:
        db = load(); items = db.setdefault("favorites", [])
        for f in items:
            if f.get("phone") == phone and str(f.get("clinic_id")) == clinic_id:
                return {"ok": True, "success": True, "favorite": f}
        item = {"id": uuid.uuid4().hex[:12], "phone": phone,
                "clinic_id": clinic_id, "created_at": int(time.time())}
        items.append(item); save(db)
    return {"ok": True, "success": True, "favorite": item}

@router.post("/api/favorites/remove")
async def remove_favorite(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    with LOCK:
        db = load()
        db["favorites"] = [f for f in db.get("favorites", [])
                           if not (f.get("phone") == phone
                                   and str(f.get("clinic_id")) == str(d.get("clinic_id", "")))]
        save(db)
    return {"ok": True}
