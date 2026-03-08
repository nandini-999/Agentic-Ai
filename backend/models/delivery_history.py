from database.database import db
from datetime import datetime

class DeliveryHistory(db.Model):
    __tablename__ = "delivery_history"

    id = db.Column(db.Integer, primary_key=True)
    photo_id = db.Column(db.Integer, db.ForeignKey("photos.id"), nullable=False)
    person_id = db.Column(db.Integer, db.ForeignKey("persons.id"), nullable=False)
    status = db.Column(db.String(50), default="pending")  # pending, delivered, failed
    delivered_at = db.Column(db.DateTime, default=datetime.utcnow)