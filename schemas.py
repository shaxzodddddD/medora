import re
def clean_phone(p):
    digits = re.sub(r"\D", "", str(p or ""))
    if len(digits) == 9: digits = "998" + digits
    return "+" + digits if digits else ""
def clean_price(v):
    digits = re.sub(r"\D", "", str(v or ""))
    return int(digits) if digits else 0
def normalize(data, default_name):
    d = dict(data or {})
    d["name"] = str(d.get("name") or d.get("clinicName") or d.get("pharmacyName") or d.get("title") or default_name).strip()
    d["phone"] = clean_phone(d.get("phone") or d.get("tel") or d.get("telefon"))
    if "price" in d: d["price"] = clean_price(d["price"])
    for k, v in list(d.items()):
        if v is None: d[k] = ""
    return d
