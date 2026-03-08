from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from database.database import db
from models.face import Face
from models.photo import Photo

face_bp = Blueprint("face", __name__)

@face_bp.route("/detect", methods=["POST"])
@jwt_required()
def detect_faces():
    data = request.json
    photo_id = data.get("photo_id")
    
    if not photo_id:
        return jsonify({"error": "Photo ID is required"}), 400
        
    photo = Photo.query.get(photo_id)
    if not photo:
        return jsonify({"error": "Photo not found"}), 404

    # Placeholder for actual face detection logic (e.g., using deepface or mediapipe)
    # For now, we simulate finding one face
    new_face = Face(
        photo_id=photo_id,
        encoding="[0.1, 0.2, ...]", # Placeholder encoding
        bbox="[10, 10, 100, 100]" # Placeholder bbox
    )
    db.session.add(new_face)
    db.session.commit()

    return jsonify({
        "message": "Face detection completed",
        "faces_detected": 1,
        "face_id": new_face.id
    }), 200

@face_bp.route("/recognize", methods=["POST"])
@jwt_required()
def recognize_face():
    # Placeholder for face recognition logic
    return jsonify({
        "message": "Face recognition placeholder",
        "person_name": "Unknown"
    }), 200