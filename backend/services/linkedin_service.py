import requests
import yaml
import os

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../config/config.yaml")

def load_config():
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def update_access_token(new_token):
    with open(CONFIG_PATH, "r") as f:
        config = yaml.safe_load(f)

    config['linkedin']['access_token'] = new_token

    with open(CONFIG_PATH, "w") as f:
        yaml.safe_dump(config, f)

def refresh_token(conf):
    url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = {
        "grant_type": "refresh_token",
        "refresh_token": conf["refresh_token"],
        "client_id": conf["client_id"],
        "client_secret": conf["client_secret"]
    }
    response = requests.post(url, data=data)
    if response.ok:
        new_token = response.json().get("access_token")
        update_access_token(new_token)
        conf["access_token"] = new_token  # update in-memory too
        return conf
    else:
        raise Exception("Failed to refresh LinkedIn access token: " + response.text)

def fetch(conf):
    def make_api_call(token):
        headers = {
            "Authorization": f"Bearer {token}",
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

        return requests.get(url, headers=headers)

    # First try with existing token
    response = make_api_call(conf["access_token"])
    if response.ok:
        return response.json()

    elif response.status_code == 401:
        # Refresh and retry
        try:
            conf = refresh_token(conf)
            response = make_api_call(conf["access_token"])
            return response.json() if response.ok else {"error": response.text}
        except Exception as e:
            return {"error": str(e)}
    else:
        return {"error": response.text}
