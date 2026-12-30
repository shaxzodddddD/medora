from fastapi import APIRouter
from fastapi.responses import JSONResponse
from database import load
import time
router = APIRouter(tags=["backup"])

@router.get("/api/backup")
@router.get("/api/ceo/backup")
def backup():
    db = load()
    return JSONResponse(db, headers={
        "Content-Disposition": f"attachment; filename=medora_backup_{int(time.time())}.json"
    })

@router.get("/api/backup/info")
def backup_info():
    db = load()
    return {"ok": True,
            "counts": {k: len(v) for k, v in db.items() if isinstance(v, list)}}
