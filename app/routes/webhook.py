from flask import Blueprint, request, jsonify

telegram_bp = Blueprint("telegram_webhook", __name__)

@telegram_bp.post("/webhook/telegram")
def telegram_webhook():
    """
    Main webhook endpoint for receiving updates from Telegram bot.
    """
    data = request.get_json()  # Telegram sends JSON
    print("Received Telegram update:", data)

    return jsonify({"status": "ok"})
