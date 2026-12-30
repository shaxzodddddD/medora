from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import hashlib
router = APIRouter(tags=["password"])

def hash_password(p):
    return hashlib.sha256(str(p).encode()).hexdigest()

@router.post("/api/password/set")
async def set_password(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    with LOCK:
        db = load()
        for u in db.setdefault("users", []):
            if u.get("phone") == phone:
                u["password"] = hash_password(d.get("password", ""))
                save(db)
                return {"ok": True, "success": True}
    return {"ok": False, "message": "Foydalanuvchi topilmadi"}

@router.post("/api/password/reset")
async def reset_password(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    saved = load().get("sms_codes", {}).get(phone, {})
    if saved.get("code") != str(d.get("code", "")):
        return {"ok": False, "message": "SMS kod xato"}
    with LOCK:
        db = load()
        for u in db.setdefault("users", []):
            if u.get("phone") == phone:
                u["password"] = hash_password(d.get("new_password", ""))
                save(db)
                return {"ok": True, "success": True, "message": "Parol yangilandi"}
    return {"ok": False, "message": "Foydalanuvchi topilmadi"}
