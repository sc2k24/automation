# Global config store (dictionary per service)
_service_config_store = {}

def set_config(service: str, input_data: dict):
    _service_config_store[service.lower()] = input_data
    return input_data

def get_config_facebook():
    data = _service_config_store.get("facebook", {})
    return {
        'APP_ID': data.get('APP_ID'),
        'APP_SECRET': data.get('APP_SECRET'),
        'ACCESS_TOKEN': data.get('ACCESS_TOKEN'),
        'AD_ACCOUNT_ID': data.get('AD_ACCOUNT_ID'),
        'PAGE_ID': data.get('PAGE_ID'),
        'IG_USER_ID': data.get('IG_USER_ID'),
    }

def get_config_linkedin():
    data = _service_config_store.get("linkedin", {})
    return {
        'ACCESS_TOKEN': data.get('ACCESS_TOKEN'),
        'REFRESH_TOKEN': data.get('REFRESH_TOKEN'),
        'LINKEDIN_CLIENT_ID': data.get('LINKEDIN_CLIENT_ID'),
        'LINKEDIN_CLIENT_SECRET': data.get('LINKEDIN_CLIENT_SECRET'),
        'LINKEDIN_AUTH_REDIRECT_URL': data.get('LINKEDIN_AUTH_REDIRECT_URL'),
    }

def get_config_whatsapp():
    data = _service_config_store.get("whatsapp", {})
    return {
        'ACCESS_TOKEN': data.get('ACCESS_TOKEN'),
        'PHONE_NUMBER_ID': data.get('PHONE_NUMBER_ID'),
        'RECIPIENT_PHONE': data.get('RECIPIENT_PHONE')
    }
    
def get_config_telegram():
    data = _service_config_store.get("telegram", {})
    return {
        'BOT_TOKEN': data.get('BOT_TOKEN'),
        'CHAT_ID': data.get('CHAT_ID')
    }