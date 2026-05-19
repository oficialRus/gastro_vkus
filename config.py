import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

MAX_BOT_TOKEN = os.getenv("MAX_BOT_TOKEN", "").strip()
CHANNEL_URL = os.getenv("CHANNEL_URL", "https://max.ru").strip()
CONTACTS_URL = os.getenv("CONTACTS_URL", "https://max.ru").strip()
WELCOME_TEXT = os.getenv(
    "WELCOME_TEXT",
    "Добро пожаловать! 👋\n\nВыберите, что вас интересует:",
).strip()

if not MAX_BOT_TOKEN:
    raise RuntimeError("Укажите MAX_BOT_TOKEN в файле .env")
