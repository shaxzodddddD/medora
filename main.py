import os, json
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

DB = "clinics.json"
def load():
    if os.path.exists(DB):
        return json.load(open(DB, encoding="utf-8"))
    return []
def save(data):
    json.dump(data, open(DB, "w", encoding="utf-8"), ensure_ascii=False)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/api/clinics")
def get_clinics():
    return load()

@app.post("/api/clinics")
async def add_clinic(req: Request):
    data = await req.json()
    clinics = load()
    data["id"] = len(clinics) + 1
    data["status"] = "pending"
    clinics.append(data)
    save(clinics)
    return {"ok": True, "clinic": data}

@app.post("/api/clinics/{cid}/approve")
def approve(cid: int):
    clinics = load()
    for c in clinics:
        if c["id"] == cid:
            c["status"] = "approved"
    save(clinics)
    return {"ok": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
