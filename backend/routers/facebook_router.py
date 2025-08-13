from flask import Blueprint, request, jsonify
from services.facebook_service import get_ads_insights, post_to_facebook, post_to_instagram

facebook_bp = Blueprint("facebook", __name__)

@facebook_bp.route('/facebook/insights', methods=['GET'])
def insights():
    try:
        data = get_ads_insights()
        return jsonify(data), 200 if "data" in data else 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@facebook_bp.route('/facebook/post', methods=['POST'])
def create_facebook_post():
    try:
        payload = request.get_json()
        image_url = payload.get("image_url")
        caption = payload.get("caption")

        if not image_url or not caption:
            return jsonify({"error": "Missing 'image_url' or 'caption'"}), 400

        result = post_to_facebook(image_url, caption)
        return jsonify(result), 200 if "facebook_post_id" in result else 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@facebook_bp.route('/instagram/post', methods=['POST'])
def create_instagram_post():
    try:
        payload = request.get_json()
        image_url = payload.get("image_url")
        caption = payload.get("caption")
        
        if not image_url or not caption:
            return jsonify({"error": "Missing 'image_url' or 'caption'"}), 400
        print(image_url,caption)
        result = post_to_instagram(image_url, caption)
        return jsonify(result), 200 if "instagram_media_id" in result else 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Router File