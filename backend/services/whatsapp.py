import requests

# === Replace with your values ===
ACCESS_TOKEN = 'EAAJpK60WQBgBPNmmZAJ0yAo5ubNjZAuaT96DKnghYbEyNpjic1dR73mdEBW10pZCKpgjADYtlrVJUWLMRMrjvitr4kJMGkVH55LkybPF43jZCm6Q8aDxclN9fV4N3QwTesANtuvn62ldXZAjZBvZAxAgEZCBWNfbtiddfhZAY60c37uGRgZC4pYEgILCOSPNEcztNlnoB6wy1ZCIy6Ic1tXAmKZBJO4TPPYscBirA3AQ0D4of8oZC5QZDZD'
PHONE_NUMBER_ID = '736795202844195'
RECIPIENT_PHONE = '919631422503'  # With country code, without '+'
MESSAGE = 'Hello, this is a WhatsApp bot message!'

url = f'https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages'
headers = {
    'Authorization': f'Bearer {ACCESS_TOKEN}',
    'Content-Type': 'application/json'
}
data = {
    "messaging_product": "whatsapp",
    "to": RECIPIENT_PHONE,
    "type": "text",
    "text": {"body": MESSAGE}
}

response = requests.post(url, headers=headers, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())