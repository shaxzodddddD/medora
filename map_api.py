from fastapi import APIRouter
from database import load
router = APIRouter(tags=["map"])

def point(item, kind):
    try: lat = float(item.get("lat") or 41.3111)
    except Exception: lat = 41.3111
    try: lng = float(item.get("lng") or item.get("lon") or 69.2797)
    except Exception: lng = 69.2797
    return {"id": item.get("id"), "name": item.get("name",""),
            "address": item.get("address",""), "phone": item.get("phone",""),
            "lat": lat, "lng": lng, "type": kind}

@router.get("/api/map")
@router.get("/api/map/points")
def points():
    db = load()
    clinics = [point(c,"clinic") for c in db.get("clinics",[]) if c.get("status")=="approved"]
    pharmacies = [point(p,"pharmacy") for p in db.get("pharmacies",[])]
    return {"ok": True, "points": clinics + pharmacies}
