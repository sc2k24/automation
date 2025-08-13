import requests

def send(conf: dict):
    message = "Hello from Dashboard via WhatsApp! 🚀"

    url = f"https://graph.facebook.com/v19.0/{conf['phone_number_id']}/messages"
    headers = {
        "Authorization": f"Bearer {conf['token']}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": conf["to"],
        "type": "text",
        "text": {"body": message}
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        return response.json() if response.ok else {"error": response.text}
    except Exception as e:
        return {"error": str(e)}
