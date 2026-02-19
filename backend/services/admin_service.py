from flask import jsonify
from models.feedback_model import Feedback
from models.user_model import User
from models import db
from sqlalchemy import func


def get_all_feedbacks():
    feedbacks = Feedback.query.all()

    result = []
    for f in feedbacks:
        result.append({
            "id": f.id,
            "user_id": f.user_id,
            "rating": f.rating,
            "comment": f.comment,
            "emotion": f.emotion,
            "created_at": f.created_at
        })

    return jsonify(result), 200


def get_summary():
    total_users = User.query.count()
    total_feedbacks = Feedback.query.count()

    avg_rating = db.session.query(func.avg(Feedback.rating)).scalar()

    emotion_counts = db.session.query(
        Feedback.emotion,
        func.count(Feedback.emotion)
    ).group_by(Feedback.emotion).all()

    emotion_summary = {}

    for emotion, count in emotion_counts:
        key = emotion if emotion is not None else "unknown"
        emotion_summary[key] = count

    return jsonify({
        "total_users": total_users,
        "total_feedbacks": total_feedbacks,
        "average_rating": float(avg_rating) if avg_rating else 0,
        "emotion_summary": emotion_summary
    }), 200

