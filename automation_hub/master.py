from automation_hub.config.loader import load_config

# Import each service
from automation_hub.services import (
    facebook_service,
    linkedin_service,
    telegram_service,
    whatsapp_service,
    email_service,
    facebook_ads_service,
)

# Load config once
config = load_config()

def run_campaign(platform: str):
    try:
        if platform == "facebook_instagram":
            return facebook_service.post(config["facebook_instagram"])
        
        elif platform == "linkedin":
            return linkedin_service.fetch(config["linkedin"])
        
        elif platform == "telegram":
            return telegram_service.send(config["telegram"])
        
        elif platform == "whatsapp":
            return whatsapp_service.send(config["whatsapp"])
        
        elif platform == "email":
            return email_service.send_bulk(config["email"], config["google_sheet"])
        
        elif platform == "facebook_ads":
            return facebook_ads_service.get_insights(config["facebook_ads"])

        else:
            return {"error": f"Unknown campaign platform: {platform}"}
        
    except Exception as e:
        return {"error": str(e)}
