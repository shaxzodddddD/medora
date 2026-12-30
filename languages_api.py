from fastapi import APIRouter
router = APIRouter(tags=["languages"])

TEXTS = {
    "uz": {"clinics": "Klinikalar", "pharmacies": "Dorixonalar", "book": "Qabulga yozilish",
           "add_clinic": "Klinikangizni qo'shing", "search": "Qidirish", "price": "Narxi"},
    "en": {"clinics": "Clinics", "pharmacies": "Pharmacies", "book": "Book appointment",
           "add_clinic": "Add your clinic", "search": "Search", "price": "Price"},
    "ru": {"clinics": "Клиники", "pharmacies": "Аптеки", "book": "Записаться на приём",
           "add_clinic": "Добавить клинику", "search": "Поиск", "price": "Цена"},
}

@router.get("/api/languages")
def languages():
    return {"ok": True, "languages": list(TEXTS.keys())}

@router.get("/api/languages/{lang}")
def language_texts(lang: str):
    return {"ok": True, "lang": lang, "texts": TEXTS.get(lang, TEXTS["uz"])}
