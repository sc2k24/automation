import requests

def post(conf: dict):
    caption = "Automated post from Dashboard 🚀"

    # --- Post to Facebook ---
    fb_url = f"https://graph.facebook.com/{conf['page_id']}/photos"
    fb_payload = {
        'url': conf['image_url'],
        'caption': caption,
        'access_token': conf['access_token']
    }
    fb_response = requests.post(fb_url, data=fb_payload)

    # --- Create Instagram Media ---
    ig_create_url = f"https://graph.facebook.com/v19.0/{conf['ig_user_id']}/media"
    ig_payload = {
        'image_url': conf['image_url'],
        'caption': caption,
        'access_token': conf['access_token']
    }
    ig_create_resp = requests.post(ig_create_url, data=ig_payload)
    if not ig_create_resp.ok:
        return {
            "facebook": fb_response.json() if fb_response.ok else fb_response.text,
            "instagram": {"error": ig_create_resp.text}
        }

    creation_id = ig_create_resp.json().get("id")

    # --- Publish Instagram Media ---
    ig_publish_url = f"https://graph.facebook.com/v19.0/{conf['ig_user_id']}/media_publish"
    ig_publish_payload = {
        'creation_id': creation_id,
        'access_token': conf['access_token']
    }
    ig_publish_resp = requests.post(ig_publish_url, data=ig_publish_payload)

    return {
        "facebook": fb_response.json() if fb_response.ok else fb_response.text,
        "instagram": ig_publish_resp.json() if ig_publish_resp.ok else ig_publish_resp.text
    }
