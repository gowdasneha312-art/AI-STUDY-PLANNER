"""
AI STUDY PLANNER - Flask Web Application
Main server entrypoint providing web UI and REST API.
"""

import os
import uuid
from flask import Flask, render_template, request, jsonify, session, send_file
from ai_engine import StudyPlannerAI

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "ai_study_planner_super_secret_key_2026")

# Initialize AI engine
ai = StudyPlannerAI()

# Check for default environment API key if any
DEFAULT_GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "").strip()


@app.route("/download")
def download_zip():
    """Download the complete AI Study Planner project as a zip file."""
    zip_path = os.path.join(os.path.dirname(__file__), "AI_Study_planner.zip")
    if os.path.exists(zip_path):
        return send_file(zip_path, as_attachment=True, download_name="AI_Study_planner.zip")
    return jsonify({"error": "Zip file not found"}), 404


@app.route("/")
def index():
    """Render the main chat application interface."""
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle chat messages from the student."""
    data = request.get_json(force=True, silent=True) or {}
    message = data.get("message", "").strip()
    session_id = data.get("session_id") or session.get("session_id") or str(uuid.uuid4())
    session["session_id"] = session_id
    
    # Check if user enabled Gemini and provided API key
    use_gemini = data.get("use_gemini", False)
    api_key = data.get("api_key", "").strip() or DEFAULT_GEMINI_KEY
    
    if not message:
        return jsonify({"error": "Empty message"}), 400

    response_data = ai.process_message(
        session_id=session_id,
        message=message,
        api_key=api_key,
        use_gemini=use_gemini
    )
    
    response_data["session_id"] = session_id
    return jsonify(response_data)


@app.route("/api/set_name", methods=["POST"])
def set_name():
    """Update student's name directly."""
    data = request.get_json(force=True, silent=True) or {}
    name = data.get("name", "").strip()
    session_id = data.get("session_id") or session.get("session_id") or str(uuid.uuid4())
    
    if name:
        ai.set_user_name(session_id, name)
        return jsonify({"status": "success", "user_name": name})
    return jsonify({"error": "No name provided"}), 400


@app.route("/api/reset", methods=["POST"])
def reset():
    """Reset the current conversation session."""
    data = request.get_json(force=True, silent=True) or {}
    session_id = data.get("session_id") or session.get("session_id")
    if session_id:
        ai.reset_session(session_id)
    session["session_id"] = str(uuid.uuid4())
    return jsonify({"status": "reset", "session_id": session["session_id"]})


@app.route("/api/status", methods=["GET"])
def status():
    """Health check and configuration status."""
    has_env_key = bool(DEFAULT_GEMINI_KEY)
    return jsonify({
        "status": "online",
        "app_name": "AI Study Planner",
        "has_default_gemini_key": has_env_key,
        "mode": "Dual Engine (Built-in Smart Study AI + Optional Gemini API)"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"=================================================")
    print(f"🚀 AI STUDY PLANNER is starting...")
    print(f"📍 Open in your browser: http://127.0.0.1:{port}")
    print(f"=================================================")
    app.run(host="127.0.0.1", port=port, debug=True)
