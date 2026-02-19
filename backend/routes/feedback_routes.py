from flask import Blueprint, request, jsonify
from services.feedback_service import submit_feedback

feedback_bp = Blueprint("feedback", __name__)

@feedback_bp.route("/submit", methods=["POST"])
def submit():
    data = request.json
    return submit_feedback(data)
