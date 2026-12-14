import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("9226558896:AAFryfyXn42dL70IA0xrkROBJ8Cc0OcfEsY", "")
ALLSPORTSAPI_API_KEY = os.getenv("1b34c45a24670b55f6b5d14bd99bb50fb18c9b302f9eb2b040522cf16881840a", "")
ADMIN_IDS = {
    int(x.strip()) for x in os.getenv("ADMIN_IDS", "").split(",")
    if x.strip().isdigit()
}

DATA_DIR = os.getenv("DATA_DIR", "/data")
DATABASE_PATH = os.path.join(DATA_DIR, "grand_ai.db")
