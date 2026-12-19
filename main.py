import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Medora API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi.responses import FileResponse
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.get("/")
def root():
    index_path = os.path.join(BASE_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"error": "index.html topilmadi", "app": "Medora"}

# ===== Ma'lumotlar (demo baza) =====
CLINICS = [
    {"id": 1, "name": "Medora Tashkent Clinic", "country": "Uzbekistan", "city": "Tashkent", "rating": 4.9, "reviews": 1240, "price": 35, "open": True, "specialties": ["Kardiolog", "Pediatr", "Stomatolog"]},
    {"id": 2, "name": "Istanbul Health Center", "country": "Turkey", "city": "Istanbul", "rating": 4.8, "reviews": 980, "price": 60, "open": True, "specialties": ["Ortoped", "Dermatolog"]},
    {"id": 3, "name": "Berlin Medical", "country": "Germany", "city": "Berlin", "rating": 4.9, "reviews": 2100, "price": 120, "open": False, "specialties": ["Nevrolog", "Oftalmolog"]},
    {"id": 4, "name": "Dubai Care Clinic", "country": "UAE", "city": "Dubai", "rating": 4.7, "reviews": 760, "price": 150, "open": True, "specialties": ["Kardiolog", "Lor"]},
]

PHARMACIES = [
    {"id": 1, "name": "Medora Pharma", "branches": 120, "countries": 12, "rating": 4.9, "open_24_7": True},
    {"id": 2, "name": "OxyMed", "branches": 85, "countries": 8, "rating": 4.8, "open_24_7": True},
    {"id": 3, "name": "FarmTrust", "branches": 64, "countries": 6, "rating": 4.7, "open_24_7": False},
]

PLANS = [
    {"id": "start", "name": "START", "price_usd": 99},
    {"id": "plus", "name": "PLUS", "price_usd": 599},
    {"id": "premium", "name": "PREMIUM", "price_usd": 2999},
    {"id": "global_vip", "name": "GLOBAL VIP", "price_usd": 4999},
]

bookings = []
orders = []

class Booking(BaseModel):
    clinic_id: int
    patient_name: str
    phone: str
    date: str
    time: str
    specialty: Optional[str] = None

class Order(BaseModel):
    pharmacy_id: int
    patient_name: str
    phone: str
    address: str
    medicines: List[str]
    total_usd: float

class SymptomCheck(BaseModel):
    age: int
    gender: str
    symptoms: List[str]
    days: int = 1
    pain_level: int = 5

# ===== Endpointlar =====
@app.get("/")
def root():
    return {"app": "Medora", "status": "ok", "message": "Medora API ishlayapti"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/api/clinics")
def get_clinics(country: Optional[str] = None, search: Optional[str] = None):
    result = CLINICS
    if country:
        result = [c for c in result if c["country"].lower() == country.lower()]
    if search:
        result = [c for c in result if search.lower() in c["name"].lower()]
    return {"count": len(result), "clinics": result}

@app.get("/api/clinics/{clinic_id}")
def get_clinic(clinic_id: int):
    for c in CLINICS:
        if c["id"] == clinic_id:
            return c
    raise HTTPException(status_code=404, detail="Klinika topilmadi")

@app.get("/api/pharmacies")
def get_pharmacies():
    return {"count": len(PHARMACIES), "pharmacies": PHARMACIES}

@app.get("/api/plans")
def get_plans():
    return {"plans": PLANS}

@app.post("/api/bookings")
def create_booking(booking: Booking):
    item = booking.model_dump()
    item["id"] = len(bookings) + 1
    item["status"] = "kutilmoqda"
    bookings.append(item)
    return {"message": "Qabulga yozildingiz", "booking": item}

@app.get("/api/bookings")
def get_bookings():
    return {"count": len(bookings), "bookings": bookings}

@app.post("/api/orders")
def create_order(order: Order):
    item = order.model_dump()
    item["id"] = len(orders) + 1
    item["status"] = "qabul_qilindi"
    orders.append(item)
    return {"message": "Buyurtma qabul qilindi", "order": item}

@app.get("/api/orders")
def get_orders():
    return {"count": len(orders), "orders": orders}

@app.post("/api/ai/symptom-check")
def symptom_check(data: SymptomCheck):
    # Demo qoidalar - real loyihada ML model ulanadi
    symptoms = [s.lower().strip() for s in data.symptoms]
    if "ko'krak og'rig'i" in symptoms or "nafas qisishi" in symptoms:
        risk, conditions = "qizil", [{"name": "Shoshilinch holat", "percent": 70}]
        advice = "Tez yordam chaqiring"
    elif "isitma" in symptoms and "yo'tal" in symptoms:
        risk, conditions = "sariq", [{"name": "Shamollash", "percent": 78}, {"name": "Gripp", "percent": 45}]
        advice = "24 soat ichida shifokorga murojaat qiling"
    else:
        risk, conditions = "yashil", [{"name": "Yengil holat", "percent": 60}]
        advice = "Uyda kuzating, holat yomonlashsa shifokorga boring"
    return {
        "risk": risk,
        "conditions": conditions,
        "advice": advice,
        "disclaimer": "Bu tashxis emas, faqat ma'lumot",
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)

