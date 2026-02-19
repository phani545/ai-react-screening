from flask import Blueprint, jsonify
from services.admin_service import get_all_feedbacks, get_summary

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/feedbacks", methods=["GET"])
def feedbacks():
    return get_all_feedbacks()

@admin_bp.route("/summary", methods=["GET"])
def summary():
    return get_summary()
