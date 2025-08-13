import requests
import yaml

# === Load YAML config ===
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)["linkedin"]

ACCESS_TOKEN = config["access_token"]
ACCOUNT_URN = config["account_urn"]

HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "LinkedIn-Version": "202506",
    "X-Restli-Protocol-Version": "2.0.0"
}

# === Fetch LinkedIn Ad Analytics ===
def fetch_ad_analytics():
    account_urn_encoded = ACCOUNT_URN.replace(":", "%3A")
    url = (
        f"https://api.linkedin.com/rest/adAnalytics?"
        f"q=analytics&pivot=COMPANY&timeGranularity=ALL"
        f"&dateRange=(start:(year:2024,month:1,day:1))"
        f"&accounts=List({account_urn_encoded})"
        f"&fields=actionClicks,clicks,follows,likes,shares,totalEngagements"
    )

    try:
        response = requests.get(url, headers=HEADERS)
        if response.ok:
            return response.json()
        else:
            return {"error": response.text}
    except Exception as e:
        return {"error": str(e)}

# === Mock / Helper functions ===
def get_user_info():
    return {"user": "test user"}  # mock

#def find_ad_accounts():
 #   return {"ad_accounts": [config["ad_account_id"]]}

def get_admin_organizations():
    return {"organizations": [config["org_urn"]]}

# === Example Usage ===
if __name__ == "__main__":
    print("Fetching ad analytics...")
    analytics = fetch_ad_analytics()
    print(analytics)

    print("\nUser info (mock):", get_user_info())
  #  print("Ad accounts (mock):", find_ad_accounts())
    print("Admin orgs (mock):", get_admin_organizations())
