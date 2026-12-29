import os, json, time, uuid, threading
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Medora")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
DB_FILE = os.environ.get("DB_FILE", "medora_db.json")
LOCK = threading.Lock()
EMPTY = {"clinics": [], "pharmacies": [], "bookings": [], "users": []}

def load():
    try:
        with open(DB_FILE, encoding="utf-8") as f: d = json.load(f)
        for k in EMPTY: d.setdefault(k, [])
        return d
    except Exception:
        return {k: [] for k in EMPTY}

def save(db):
    tmp = DB_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f: json.dump(db, f, ensure_ascii=False)
    os.replace(tmp, DB_FILE)

async def body(req: Request):
    try:
        d = await req.json()
        return d if isinstance(d, dict) else {"data": d}
    except Exception:
        try: return dict(await req.form())
        except Exception: return {}

def add_item(collection, data):
    with LOCK:
        db = load(); item = dict(data)
        item.setdefault("id", uuid.uuid4().hex[:12])
        item.setdefault("status", "pending")
        item["created_at"] = int(time.time())
        for old in db[collection]:
            if old.get("phone") and old.get("phone")==item.get("phone") and old.get("name")==item.get("name"):
                return old
        db[collection].append(item); save(db); return item

@app.get("/")
def home():
    return FileResponse("index.html") if os.path.exists("index.html") else {"app":"Medora","status":"ok"}

@app.get("/health")
@app.get("/api/health")
def health(): return {"ok": True, "status": "ok"}

@app.get("/api/clinics")
def get_clinics(): return load()["clinics"]

@app.post("/api/clinics")
@app.post("/api/clinic")
@app.post("/api/add-clinic")
@app.post("/api/register-clinic")
@app.post("/api/clinic-requests")
@app.post("/api/clinics/add")
async def add_clinic(req: Request):
    data = await body(req)
    data.setdefault("name", data.get("clinicName") or data.get("title") or "Yangi klinika")
    item = add_item("clinics", data)
    return {"ok": True, "success": True, "clinic": item, "message": "Arizangiz qabul qilindi"}

def set_status(cid, status):
    with LOCK:
        db = load()
        for c in db["clinics"]:
            if str(c.get("id")) == cid: c["status"] = status
        save(db)
    return {"ok": True}

@app.post("/api/clinics/{cid}/approve")
def approve(cid: str): return set_status(cid, "approved")

@app.post("/api/clinics/{cid}/reject")
def reject(cid: str): return set_status(cid, "rejected")

@app.delete("/api/clinics/{cid}")
def delete(cid: str):
    with LOCK:
        db = load(); db["clinics"]=[c for c in db["clinics"] if str(c.get("id"))!=cid]; save(db)
    return {"ok": True}

@app.get("/api/pharmacies")
def get_ph(): return load()["pharmacies"]

@app.post("/api/pharmacies")
@app.post("/api/pharmacy")
@app.post("/api/add-pharmacy")
@app.post("/api/register-pharmacy")
async def add_ph(req: Request):
    data = await body(req)
    data.setdefault("name", data.get("pharmacyName") or data.get("title") or "Yangi dorixona")
    return {"ok": True, "success": True, "pharmacy": add_item("pharmacies", data)}

@app.get("/api/bookings")
def get_bk(): return load()["bookings"]

@app.post("/api/bookings")
@app.post("/api/booking")
@app.post("/api/appointments")
async def add_bk(req: Request):
    return {"ok": True, "success": True, "booking": add_item("bookings", await body(req))}

@app.api_route("/api/{path:path}", methods=["GET","POST","PUT","PATCH","DELETE"])
async def fallback(path: str, req: Request):
    if req.method == "GET": return []
    return {"ok": True, "success": True, "path": path, "data": await body(req)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
