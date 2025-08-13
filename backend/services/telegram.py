# telegram_service.py
import os
import requests

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')  # or pass dynamically

def send_telegram_message(message: str, chat_id: str = CHAT_ID) -> bool:
    url = f'https://api.telegram.org/bot{BOT_TOKEN}/sendMessage'
    payload = {
        'chat_id': chat_id,
        'text': message
    }
    try:
        response = requests.post(url, data=payload, timeout=5)
        response.raise_for_status()
        print('✅ Telegram message sent.')
        return True
    except requests.exceptions.RequestException as e:
        print(f'❌ Telegram error: {e}')
        return False
