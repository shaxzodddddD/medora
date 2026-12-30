from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["video"])

@router.get("/api/video")
def get_calls():
    return load().get("video_calls", [])

@router.post("/api/video")
@router.post("/api/video/start")
async def start_call(req: Request):
    d = await body(req)
    room = uuid.uuid4().hex[:10]
    item = {"id": uuid.uuid4().hex[:12], "room": room,
            "doctor_id": str(d.get("doctor_id", "")),
            "patient": str(d.get("patient", "")), "phone": clean_phone(d.get("phone")),
            "link": f"https://meet.jit.si/medora-{room}",
            "status": "waiting", "created_at": int(time.time())}
    with LOCK:
        db = load(); db.setdefault("video_calls", []).append(item); save(db)
    return {"ok": True, "success": True, "call": item}

@router.post("/api/video/{cid}/end")
def end_call(cid: str):
    with LOCK:
        db = load()
        for c in db.get("video_calls", []):
            if str(c.get("id")) == cid: c["status"] = "ended"
        save(db)
    return {"ok": True}
