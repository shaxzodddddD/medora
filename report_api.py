from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from database import load
router = APIRouter(tags=["report"])

@router.get("/api/report/clinics.csv")
@router.get("/api/ceo/report.csv")
def clinics_csv():
    rows = ["id,nomi,telefon,manzil,holat"]
    for c in load().get("clinics", []):
        def clean(v): return str(v or "").replace(",", " ").replace("\n", " ")
        rows.append(",".join([clean(c.get("id")), clean(c.get("name")),
                              clean(c.get("phone")), clean(c.get("address")),
                              clean(c.get("status"))]))
    return PlainTextResponse("\n".join(rows), media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=medora_klinikalar.csv"})

@router.get("/api/report/bookings.csv")
def bookings_csv():
    rows = ["id,ism,telefon,sana,vaqt,klinika"]
    for b in load().get("bookings", []):
        def clean(v): return str(v or "").replace(",", " ").replace("\n", " ")
        rows.append(",".join([clean(b.get("id")), clean(b.get("name")),
                              clean(b.get("phone")), clean(b.get("date")),
                              clean(b.get("time")), clean(b.get("clinic_id"))]))
    return PlainTextResponse("\n".join(rows), media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=medora_yozilishlar.csv"})
