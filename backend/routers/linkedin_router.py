from flask import Blueprint, request, jsonify
from services.linkedin_service_reset import (  # ✅ Updated import name
    get_user_info, find_ad_accounts, get_ad_account, create_campaign_group,
    find_campaign_groups, get_campaign_group, delete_campaign_group,
    update_campaign_group, create_creative, get_creative,
    update_creative, delete_creative, get_ad_analytics, get_admin_organizations
)

linkedin_bp = Blueprint("linkedin", __name__)

@linkedin_bp.route("/linkedin/user-info", methods=["GET"])
def user_info():
    try:
        return jsonify(get_user_info())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/ad-accounts", methods=["GET"])
def ad_accounts():
    try:
        return jsonify(find_ad_accounts())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/ad-accounts/<account_id>", methods=["GET"])
def ad_account(account_id):
    try:
        return jsonify(get_ad_account(account_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/campaign-group", methods=["POST"])
def campaign_group_create():
    try:
        data = request.get_json()
        account_id = data["account_id"]
        account_urn = data["account_urn"]
        return jsonify(create_campaign_group(account_id, account_urn))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/campaign-groups/<account_id>", methods=["GET"])
def campaign_groups(account_id):
    try:
        return jsonify(find_campaign_groups(account_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/campaign-group/<account_id>/<campaign_group_id>", methods=["GET"])
def get_campaign(account_id, campaign_group_id):
    try:
        return jsonify(get_campaign_group(account_id, campaign_group_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/campaign-group/<account_id>/<campaign_group_id>", methods=["DELETE"])
def delete_campaign(account_id, campaign_group_id):
    try:
        return jsonify(delete_campaign_group(account_id, campaign_group_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/campaign-group/<account_id>/<campaign_group_id>", methods=["PATCH"])
def update_campaign(account_id, campaign_group_id):
    try:
        updates = request.get_json()
        return jsonify(update_campaign_group(account_id, campaign_group_id, updates))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/creative", methods=["POST"])
def creative_create():
    try:
        data = request.get_json()
        account_id = data["account_id"]
        campaign_urn = data["campaign_urn"]
        share_urn = data["share_urn"]
        return jsonify(create_creative(account_id, campaign_urn, share_urn))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/creative/<account_id>/<creative_id>", methods=["GET"])
def get_creative_route(account_id, creative_id):
    try:
        return jsonify(get_creative(account_id, creative_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/creative/<account_id>/<creative_id>", methods=["PATCH"])
def update_creative_route(account_id, creative_id):
    try:
        updates = request.get_json()
        return jsonify(update_creative(account_id, creative_id, updates))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/creative/<account_id>/<creative_id>", methods=["DELETE"])
def delete_creative_route(account_id, creative_id):
    try:
        return jsonify(delete_creative(account_id, creative_id))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/analytics", methods=["POST"])
def analytics():
    try:
        data = request.get_json()
        account_urn = data["account_urn"]
        return jsonify(get_ad_analytics(account_urn))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@linkedin_bp.route("/linkedin/organizations", methods=["GET"])
def organizations():
    try:
        return jsonify(get_admin_organizations())
    except Exception as e:
        return jsonify({"error": str(e)}), 500
