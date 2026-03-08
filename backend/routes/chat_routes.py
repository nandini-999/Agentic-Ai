from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/", methods=["POST"])
@jwt_required()
def chat():

    data = request.json
    if not data or not data.get("message"):
        return jsonify({"error": "Message is required"}), 400

    message = data.get("message")
    
    # Placeholder for actual chatbot integration (e.g., Groq, OpenAI, etc.)
    # In a real app, we would process the message and return a smart response
    return jsonify({
        "response": f"AI Assistant received: '{message}'. How can I help you today?"
    }), 200