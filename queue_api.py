from fastapi import APIRouter, Request
from database import load, save, LOCK
from schemas import clean_phone
from clinics_api import body
import time, uuid
router = APIRouter(tags=["queue"])

@router.get("/api/queue")
def get_queue(clinic_id: str = ""):
    items = [q for q in load().get("queue", []) if q.get("status") == "waiting"]
    if clinic_id:
        items = [q for q in items if str(q.get("clinic_id")) == clinic_id]
    return items

@router.post("/api/queue")
async def join_queue(req: Request):
    d = await body(req)
    with LOCK:
        db = load(); queue = db.setdefault("queue", [])
        waiting = [q for q in queue if q.get("status") == "waiting"
                   and str(q.get("clinic_id")) == str(d.get("clinic_id", ""))]
        item = {"id": uuid.uuid4().hex[:12], "number": len(waiting) + 1,
                "clinic_id": str(d.get("clinic_id", "")),
                "name": str(d.get("name", "")), "phone": clean_phone(d.get("phone")),
                "status": "waiting", "created_at": int(time.time())}
        queue.append(item); save(db)
    return {"ok": True, "success": True, "queue": item,
            "message": f"Navbatingiz: {item['number']}"}

@router.post("/api/queue/{qid}/done")
def done_queue(qid: str):
    with LOCK:
        db = load()
        for q in db.get("queue", []):
            if str(q.get("id")) == qid: q["status"] = "done"
        save(db)
    return {"ok": True}
