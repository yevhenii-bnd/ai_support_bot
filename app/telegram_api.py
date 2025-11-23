import requests
import os

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/"

def send_message(chat_id: int, text: str):
    """
    Send a text message to a Telegram chat.
    """
    url = API_URL + "sendMessage"
    payload = {"chat_id": chat_id, "text": text}

    response = requests.post(url, json=payload)
    return response.json()
