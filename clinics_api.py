from fastapi import APIRouter, Request
from database import load, add_item, set_status, delete_item
from schemas import normalize
router = APIRouter(tags=["clinics"])

async def body(req: Request):
    try:
        d = await req.json()
        return d if isinstance(d, dict) else {"data": d}
    except Exception:
        try: return dict(await req.form())
        except Exception: return {}

@router.get("/api/clinics")
def get_clinics(): return load()["clinics"]

@router.post("/api/clinics")
@router.post("/api/clinic")
@router.post("/api/add-clinic")
@router.post("/api/register-clinic")
@router.post("/api/clinic-requests")
@router.post("/api/clinics/add")
async def add_clinic(req: Request):
    item = add_item("clinics", normalize(await body(req), "Yangi klinika"))
    return {"ok": True, "success": True, "clinic": item, "message": "Arizangiz qabul qilindi"}

@router.post("/api/clinics/{cid}/approve")
def approve(cid: str): return set_status("clinics", cid, "approved")

@router.post("/api/clinics/{cid}/reject")
def reject(cid: str): return set_status("clinics", cid, "rejected")

@router.delete("/api/clinics/{cid}")
def delete(cid: str): return delete_item("clinics", cid)
