from database.database import db

class Face(db.Model):
    __tablename__ = "faces"

    id = db.Column(db.Integer, primary_key=True)
    photo_id = db.Column(db.Integer, db.ForeignKey("photos.id"), nullable=False)
    person_id = db.Column(db.Integer, db.ForeignKey("persons.id"))
    encoding = db.Column(db.Text, nullable=False)  # JSON string or pickle
    bbox = db.Column(db.String(255))  # JSON string of [top, right, bottom, left]