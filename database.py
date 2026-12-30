import os, json, threading, shutil, time, uuid
from config import DB_FILE, BACKUP_FILE
LOCK = threading.Lock()
EMPTY = {"clinics": [], "pharmacies": [], "bookings": [], "users": []}

def load():
    for path in (DB_FILE, BACKUP_FILE):
        try:
            with open(path, encoding="utf-8") as f:
                d = json.load(f)
            for k in EMPTY: d.setdefault(k, [])
            return d
        except Exception:
            continue
    return {k: [] for k in EMPTY}

def save(db):
    tmp = DB_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)
    os.replace(tmp, DB_FILE)
    try: shutil.copyfile(DB_FILE, BACKUP_FILE)
    except Exception: pass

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

def set_status(collection, cid, status):
    with LOCK:
        db = load()
        for c in db[collection]:
            if str(c.get("id")) == str(cid): c["status"] = status
        save(db)
    return {"ok": True}

def delete_item(collection, cid):
    with LOCK:
        db = load()
        db[collection] = [c for c in db[collection] if str(c.get("id")) != str(cid)]
        save(db)
    return {"ok": True}
