import os
import sys
from flask import Flask, request, jsonify, render_template, redirect
from flask_cors import CORS
import requests
import yaml

# Add sibling folder to sys.path so Flask can import automation_hub
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import set_config
from routers.facebook_router import facebook_bp 
#from routers.linkedin_router import linkedin_bp
from automation_hub.master import run_campaign  # ✅ Import the automation hub trigger

# Initialize Flask App with correct template/static folders
app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)

# ---------------- Frontend Route ---------------- #
@app.route("/")
def dashboard():
    return render_template("index.html")

# ---------------- API Routes ---------------- #

@app.route('/api/facebook-config', methods=['POST'])
def facebook_config():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Missing JSON payload"}), 400
        set_config('facebook', data)
        return jsonify({"message": "Facebook config saved successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/linkedin-config', methods=['POST'])
def linkedin_config():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Missing JSON payload"}), 400
        set_config('linkedin', data)
        return jsonify({"message": "LinkedIn config saved successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/whatsapp-config', methods=['POST'])
def whatsapp_config():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Missing JSON payload"}), 400
        set_config('whatsapp', data)
        return jsonify({"message": "WhatsApp config saved successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ✅ Campaign Execution Route
@app.route('/api/run/<platform>', methods=['GET'])
def run_platform(platform):
    try:
        result = run_campaign(platform)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------- LinkedIn OAuth Routes ---------------- #
LINKEDIN_CLIENT_ID = "86tgzwim8fzp5w"
LINKEDIN_CLIENT_SECRET = "WPL_AP1.aOe9c2WEZYM9J0II.ijkQ8g=="
LINKEDIN_REDIRECT_URI = "http://localhost:5000/linkedin/callback"
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../config/config.yaml")

@app.route("/linkedin/login")
def linkedin_login():
    scope = "r_liteprofile r_emailaddress rw_organization_admin w_member_social w_organization_social r_ads r_ads_reporting"
    auth_url = (
        "https://www.linkedin.com/oauth/v2/authorization"
        f"?response_type=code"
        f"&client_id={LINKEDIN_CLIENT_ID}"
        f"&redirect_uri={LINKEDIN_REDIRECT_URI}"
        f"&scope={scope.replace(' ', '%20')}"
    )
    return redirect(auth_url)

@app.route("/linkedin/callback")
def linkedin_callback():
    code = request.args.get("code")
    if not code:
        return "Missing authorization code", 400

    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    payload = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": LINKEDIN_REDIRECT_URI,
        "client_id": LINKEDIN_CLIENT_ID,
        "client_secret": LINKEDIN_CLIENT_SECRET
    }

    response = requests.post(token_url, data=payload)
    if response.ok:
        data = response.json()
        access_token = data.get("access_token")
        refresh_token = data.get("refresh_token", None)

        with open(CONFIG_PATH, "r") as f:
            config = yaml.safe_load(f)

        config["linkedin"]["access_token"] = access_token
        if refresh_token:
            config["linkedin"]["refresh_token"] = refresh_token

        with open(CONFIG_PATH, "w") as f:
            yaml.safe_dump(config, f)

        return f"✅ LinkedIn token saved: {access_token[:20]}..."
    else:
        return f"❌ Failed to fetch token: {response.text}", 500

# ---------------- Register Blueprints ---------------- #
app.register_blueprint(facebook_bp, url_prefix="/api")
#app.register_blueprint(linkedin_bp, url_prefix="/api")

# ---------------- Start Flask Server ---------------- #
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
