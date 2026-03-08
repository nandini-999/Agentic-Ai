from database.database import db
from datetime import datetime

class Person(db.Model):
    __tablename__ = "persons"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    faces = db.relationship("Face", backref="person", lazy=True)
    deliveries = db.relationship("DeliveryHistory", backref="person", lazy=True)