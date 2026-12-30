import os
APP_NAME = "Medora"
PORT = int(os.environ.get("PORT", 10000))
DB_FILE = os.environ.get("DB_FILE", "medora_db.json")
BACKUP_FILE = DB_FILE + ".bak"
CEO_LOGIN = os.environ.get("CEO_LOGIN", "shax")
CEO_PASSWORD = os.environ.get("CEO_PASSWORD", "11223344")
