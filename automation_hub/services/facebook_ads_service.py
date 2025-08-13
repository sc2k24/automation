from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.adsinsights import AdsInsights

def get_insights(conf: dict):
    try:
        FacebookAdsApi.init(conf["app_id"], conf["app_secret"], conf["access_token"])
        ad_account = AdAccount(conf["ad_account_id"])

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
        return {"data": [i.export_all_data() for i in insights]}
    except Exception as e:
        return {"error": str(e)}
