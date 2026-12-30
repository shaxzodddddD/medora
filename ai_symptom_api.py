from fastapi import APIRouter, Request
from clinics_api import body
router = APIRouter(tags=["ai"])

RULES = [
    (["bosh", "og'riq", "bosh og"], "Nevrolog", "Bosh og'rig'i nevrologga tegishli bo'lishi mumkin"),
    (["tish", "milk"], "Stomatolog", "Tish muammosi bilan stomatologga boring"),
    (["ko'z", "korish", "ko'rish"], "Oftalmolog", "Ko'z muammosi bilan oftalmologga boring"),
    (["quloq", "tomoq", "burun"], "LOR", "Quloq, tomoq, burun muammosi LOR shifokoriga tegishli"),
    (["yurak", "kokrak", "ko'krak"], "Kardiolog", "Yurak sohasidagi og'riqda kardiologga tez boring"),
    (["qorin", "oshqozon", "ich"], "Gastroenterolog", "Qorin og'rig'i gastroenterologga tegishli bo'lishi mumkin"),
    (["teri", "toshma", "qichish"], "Dermatolog", "Teri muammosi bilan dermatologga boring"),
    (["bola", "farzand"], "Pediatr", "Bolalar uchun pediatrga boring"),
    (["isitma", "yo'tal", "shamollash"], "Terapevt", "Avval terapevtga boring, u yo'naltiradi"),
]

@router.post("/api/ai/symptom")
@router.post("/api/ai/check")
async def check_symptom(req: Request):
    d = await body(req)
    text = str(d.get("text") or d.get("symptom") or "").lower()
    for words, doctor, advice in RULES:
        if any(w in text for w in words):
            return {"ok": True, "doctor": doctor, "advice": advice,
                    "warning": "Bu aniq tashxis emas, shifokor ko'rigi shart"}
    return {"ok": True, "doctor": "Terapevt",
            "advice": "Avval terapevtga boring, u kerakli shifokorga yo'naltiradi",
            "warning": "Bu aniq tashxis emas, shifokor ko'rigi shart"}
