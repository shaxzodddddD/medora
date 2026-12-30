import os, json, time, uuid, threading
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
DB = "medora_db.json"
LOCK = threading.Lock()

def load():
    try:
        return json.load(open(DB, encoding="utf-8"))
    except Exception:
        return {"clinics": [], "pharmacies": [], "bookings": []}

def save(db):
    json.dump(db, open(DB, "w", encoding="utf-8"), ensure_ascii=False)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/api/clinics")
def get_clinics():
    return load()["clinics"]

@app.post("/api/clinics")
async def add_clinic(req: Request):
    try:
        data = await req.json()
    except Exception:
        data = {}
    with LOCK:
        db = load()
        data["id"] = uuid.uuid4().hex[:12]
        data["status"] = "pending"
        data["created_at"] = int(time.time())
        db["clinics"].append(data)
        save(db)
    return {"ok": True, "clinic": data}

@app.post("/api/clinics/{cid}/approve")
def approve(cid: str):
    with LOCK:
        db = load()
        for c in db["clinics"]:
            if str(c.get("id")) == cid:
                c["status"] = "approved"
        save(db)
    return {"ok": True}

@app.get("/api/pharmacies")
def get_pharmacies():
    return load()["pharmacies"]

@app.post("/api/pharmacies")
async def add_pharmacy(req: Request):
    try:
        data = await req.json()
    except Exception:
        data = {}
    with LOCK:
        db = load()
        data["id"] = uuid.uuid4().hex[:12]
        data["status"] = "pending"
        db["pharmacies"].append(data)
        save(db)
    return {"ok": True, "pharmacy": data}

@app.api_route("/api/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def fallback(path: str, req: Request):
    if req.method == "GET":
        return []
    return {"ok": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
