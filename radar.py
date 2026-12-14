import os
import requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

mensaje = (
    "🚀 RADAR DE VUELOS ACTIVADO\n\n"
    "GitHub Actions se ha conectado correctamente con Telegram.\n"
    "El sistema está preparado para incorporar los buscadores."
)

respuesta = requests.post(
    url,
    json={
        "chat_id": CHAT_ID,
        "text": mensaje
    },
    timeout=20
)

respuesta.raise_for_status()

print("Mensaje enviado correctamente a Telegram.")
