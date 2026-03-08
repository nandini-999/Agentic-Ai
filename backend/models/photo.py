from database.database import db
from datetime import datetime

class Photo(db.Model):
    __tablename__ = "photos"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    filepath = db.Column(db.String(500), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    # Relationships
    faces = db.relationship("Face", backref="photo", lazy=True, cascade="all, delete-orphan")
    deliveries = db.relationship("DeliveryHistory", backref="photo", lazy=True)