import os
import uuid
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename
from database.database import db
from models.photo import Photo

photo_bp = Blueprint("photo", __name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@photo_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_photo():
    user_id = get_jwt_identity()

    if "photo" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["photo"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        
        # Generate a unique filename to avoid collisions
        ext = file.filename.rsplit(".", 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{ext}"
        filepath = os.path.join(UPLOAD_FOLDER, unique_filename)
        
        file.save(filepath)

        photo = Photo(
            filename=secure_filename(file.filename),
            filepath=filepath,
            user_id=user_id
        )

        db.session.add(photo)
        db.session.commit()

        return jsonify({
            "message": "Photo uploaded successfully",
            "photo": {
                "id": photo.id,
                "filename": photo.filename,
                "uploaded_at": photo.uploaded_at.isoformat()
            }
        }), 201

    return jsonify({"error": "File type not allowed"}), 400


@photo_bp.route("/", methods=["GET"])
@jwt_required()
def get_photos():
    user_id = get_jwt_identity()
    photos = Photo.query.filter_by(user_id=user_id).all()
    
    return jsonify({
        "photos": [{
            "id": p.id,
            "filename": p.filename,
            "uploaded_at": p.uploaded_at.isoformat()
        } for p in photos]
    }), 200