from fastapi import APIRouter, Request
from database import load, save, LOCK
from clinics_api import body
import time, uuid
router = APIRouter(tags=["chat"])

@router.get("/api/chat")
def get_chat(clinic_id: str = ""):
    items = load().get("chat", [])
    if clinic_id:
        items = [m for m in items if str(m.get("clinic_id")) == clinic_id]
    return items[-100:]

@router.post("/api/chat")
@router.post("/api/messages")
async def add_message(req: Request):
    d = await body(req)
    item = {"id": uuid.uuid4().hex[:12], "clinic_id": str(d.get("clinic_id","")),
            "name": str(d.get("name","Bemor")), "text": str(d.get("text","")),
            "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("chat", []).append(item); save(db)
    return {"ok": True, "success": True, "message": item}
