import requests

def send(conf: dict):
    message = "Hello from Dashboard! 🚀"

    url = f"https://api.telegram.org/bot{conf['bot_token']}/sendMessage"
    payload = {
        'chat_id': conf['chat_id'],
        'text': message
    }

    try:
        response = requests.post(url, data=payload)
        return response.json() if response.ok else {"error": response.text}
    except Exception as e:
        return {"error": str(e)}
