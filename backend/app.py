from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

from config import Config
from database.database import db, init_db_schema

from routes.auth_routes import auth_bp
from routes.photo_routes import photo_bp
from routes.face_routes import face_bp
from routes.chat_routes import chat_bp
from routes.delivery_routes import delivery_bp

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    Migrate(app, db)
    JWTManager(app)
    CORS(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(photo_bp, url_prefix="/photo")
    app.register_blueprint(face_bp, url_prefix="/face")
    app.register_blueprint(chat_bp, url_prefix="/chat")
    app.register_blueprint(delivery_bp, url_prefix="/delivery")

    @app.route("/")
    def index():
        return {
            "message": "Welcome to Drishyamitra API",
            "endpoints": {
                "auth": "/auth",
                "photo": "/photo",
                "face": "/face",
                "chat": "/chat",
                "delivery": "/delivery"
            }
        }

    init_db_schema(app)

    return app


app = create_app()

if __name__ == "__main__":
    print("========================================")
    print("Drishyamitra Backend is now running!")
    print("API available at: http://127.0.0.1:5000")
    print("========================================")
    app.run(debug=True, port=5000)