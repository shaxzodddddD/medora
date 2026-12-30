from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, random
router = APIRouter(tags=["sms"])

@router.post("/api/sms/send")
async def send_code(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    code = str(random.randint(1000, 9999))
    with LOCK:
        db = load()
        db.setdefault("sms_codes", {})[phone] = {"code": code, "time": int(time.time())}
        save(db)
    # Haqiqiy SMS ulanguncha kod javobda chiqadi, test uchun
    return {"ok": True, "success": True, "phone": phone, "code": code,
            "message": "Kod yuborildi"}

@router.post("/api/sms/check")
async def check_code(req: Request):
    d = await body(req)
    phone = clean_phone(d.get("phone"))
    saved = load().get("sms_codes", {}).get(phone, {})
    if saved.get("code") == str(d.get("code", "")) and int(time.time()) - saved.get("time", 0) < 300:
        return {"ok": True, "valid": True}
    return {"ok": True, "valid": False, "message": "Kod xato yoki muddati o'tgan"}
