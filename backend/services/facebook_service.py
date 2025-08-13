
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.adsinsights import AdsInsights
from config.settings import get_config_facebook
import requests
config = get_config_facebook()
APP_ID = config['APP_ID']
APP_SECRET = config['APP_SECRET']
ACCESS_TOKEN = config['ACCESS_TOKEN']
AD_ACCOUNT_ID = config['AD_ACCOUNT_ID']
PAGE_ID = config['PAGE_ID']
IG_USER_ID = config['IG_USER_ID']


# Initialize Facebook Ads API
FacebookAdsApi.init(APP_ID, APP_SECRET, ACCESS_TOKEN)

def get_ads_insights():
    try:
        ad_account = AdAccount(AD_ACCOUNT_ID)
        fields = [
            AdsInsights.Field.campaign_name,
            AdsInsights.Field.impressions,
            AdsInsights.Field.clicks,
            AdsInsights.Field.spend,
            AdsInsights.Field.reach,
            AdsInsights.Field.cpc,
            AdsInsights.Field.ctr,
        ]
        params = {
            'date_preset': 'last_7d',
            'level': 'campaign',
            'limit': 10,
        }
        insights = ad_account.get_insights(fields=fields, params=params)
        print('Ad Data Retrieved Successfully')
        return {"data": [i.export_all_data() for i in insights]} # type: ignore
    except Exception as e:
        return {"error": str(e)}

def post_to_facebook(image_url: str, caption: str):
    config = get_config_facebook()
    PAGE_ID = config['PAGE_ID']
    ACCESS_TOKEN = config['ACCESS_TOKEN']
    print(f"PAGE_ID is: {PAGE_ID}")
    fb_url = f"https://graph.facebook.com/{PAGE_ID}/photos"
    fb_payload = {
        'url': image_url,
        'caption': caption,
        'access_token': ACCESS_TOKEN
    }
    response = requests.post(fb_url, data=fb_payload)
    if response.ok:
        print(f'Facebook Post Created Successfully with ID:{response.json().get('post_id')}')
        return {"facebook_post_id": response.json().get('post_id')}
    else:
        print('Facebook Post Creation Request Failed Pls try again')
        return {"error": response.text}

def post_to_instagram(image_url: str, caption: str):
    # Step 1: Create media object
    create_url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/media"
    create_payload = {
        'image_url': image_url,
        'caption': caption,
        'access_token': ACCESS_TOKEN
    }
    create_resp = requests.post(create_url, data=create_payload)
    print(create_resp)
    if not create_resp.ok:
        return {"error": "Failed to create IG media object: " + create_resp.text}

    creation_id = create_resp.json().get('id')

    # Step 2: Publish media
    publish_url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/media_publish"
    publish_payload = {
        'creation_id': creation_id,
        'access_token': ACCESS_TOKEN
    }
    publish_resp = requests.post(publish_url, data=publish_payload)
    if publish_resp.ok:
        print(f'Instagram Post Created with ID:{publish_resp.json().get('id')}')
        return {"instagram_media_id": publish_resp.json().get('id')}
    else:
        print(f'Instagram Post Creation Request Failed Pls Try Again')
        return {"error": "Instagram post failed: " + publish_resp.text}
