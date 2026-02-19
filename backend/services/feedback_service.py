from flask import jsonify
from models.feedback_model import Feedback
from models import db
from ml.sentiment_model import predict_emotion


def submit_feedback(data):
    user_id = data.get("user_id")
    rating = data.get("rating")
    comment = data.get("comment")

    if not user_id or not rating or not comment:
        return jsonify({"error": "All fields are required"}), 400

    # 🔥 Predict emotion using ML model
    predicted_emotion = predict_emotion(comment)

    new_feedback = Feedback(
        user_id=user_id,
        rating=rating,
        comment=comment,
        emotion=predicted_emotion
    )

    db.session.add(new_feedback)
    db.session.commit()

    return jsonify({
        "message": "Feedback submitted successfully",
        "predicted_emotion": predicted_emotion
    }), 201
