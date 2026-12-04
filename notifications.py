import os
from dotenv import load_dotenv

load_dotenv()

WHATSAPP_PHONE = os.getenv("WHATSAPP_PHONE", "")


def numero_whatsapp() -> str:
    return "".join(c for c in WHATSAPP_PHONE if c.isdigit())