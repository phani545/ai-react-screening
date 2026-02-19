from models import db
from datetime import datetime

class Feedback(db.Model):
    __tablename__ = "feedback"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, nullable=False)
    emotion = db.Column(db.String(50))  # will fill later with AI
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
