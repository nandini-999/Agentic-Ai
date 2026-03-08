from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from database.database import db
from models.delivery_history import DeliveryHistory
from models.photo import Photo
from models.person import Person

delivery_bp = Blueprint("delivery", __name__)

@delivery_bp.route("/send", methods=["POST"])
@jwt_required()
def send_photo():
    data = request.json
    photo_id = data.get("photo_id")
    person_id = data.get("person_id")

    if not photo_id or not person_id:
        return jsonify({"error": "Photo ID and Person ID are required"}), 400

    photo = Photo.query.get(photo_id)
    person = Person.query.get(person_id)

    if not photo or not person:
        return jsonify({"error": "Photo or Person not found"}), 404

    # Simulate delivery process
    delivery = DeliveryHistory(
        photo_id=photo_id,
        person_id=person_id,
        status="delivered"
    )
    db.session.add(delivery)
    db.session.commit()

    return jsonify({
        "message": f"Photo '{photo.filename}' successfully delivered to {person.name}",
        "delivery_id": delivery.id
    }), 201

@delivery_bp.route("/history", methods=["GET"])
@jwt_required()
def get_delivery_history():
    history = DeliveryHistory.query.all()
    
    return jsonify({
        "history": [{
            "id": h.id,
            "photo_id": h.photo_id,
            "person_id": h.person_id,
            "status": h.status,
            "delivered_at": h.delivered_at.isoformat()
        } for h in history]
    }), 200