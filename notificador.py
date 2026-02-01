# notificador.py

import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def enviar_mensaje(texto):
    """
    Envía un mensaje por Telegram.
    Si no hay token configurado, hace print.
    """
    if not TOKEN or not CHAT_ID:
        print(texto)
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": texto
    }

    try:
        requests.post(url, json=payload, timeout=5)
    except Exception as e:
        print(f"Error enviando Telegram: {e}")
