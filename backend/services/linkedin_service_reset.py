import requests

def fetch(conf: dict):
    headers = {
        "Authorization": f"Bearer {conf['token']}",
        "LinkedIn-Version": "202506",
        "X-Restli-Protocol-Version": "2.0.0"
    }

    account_urn_encoded = conf["account_urn"].replace(":", "%3A")

    url = (
        f"https://api.linkedin.com/rest/adAnalytics?"
        f"q=analytics&pivot=COMPANY&timeGranularity=ALL"
        f"&dateRange=(start:(year:2024,month:1,day:1))"
        f"&accounts=List({account_urn_encoded})"
        f"&fields=actionClicks,clicks,follows,likes,shares,totalEngagements"
    )

    try:
        response = requests.get(url, headers=headers)
        return response.json() if response.ok else {"error": response.text}
    except Exception as e:
        return {"error": str(e)}

def find_ad_accounts(token: str):
    headers = {
        "Authorization": f"Bearer {token}",
        "LinkedIn-Version": "202506",
        "X-Restli-Protocol-Version": "2.0.0"
    }

    url = "https://api.linkedin.com/rest/adAccounts?q=search"

    try:
        response = requests.get(url, headers=headers)
        return response.json() if response.ok else {"error": response.text}
    except Exception as e:
        return {"error": str(e)}
    

def get_user_info():
    return {"message": "working"}
