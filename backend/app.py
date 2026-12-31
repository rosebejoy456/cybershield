
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
from routes.prediction_routes import prediction_bp
from security.encryption import encrypt_data
from security.encryption import encrypt_data, decrypt_data

from config import Config
from database import get_db_connection, initialize_database
from services.ml_services import load_model, get_model_status

load_dotenv()

app = Flask(__name__)
app.register_blueprint(prediction_bp)
app.config.from_object(Config)

CORS(app)

# Initialize database
initialize_database()
load_model()


@app.route("/")
def home():
    return jsonify({
        "message": "CyberShield backend is running!",
        "status": "success"
    })


@app.route("/api/test")
def test():
    return jsonify({
        "message": "Flask API is working.",
        "status": "success"
    })


# Receive and store URLs

@app.route("/api/scan", methods=["POST"])
def scan_url():

    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({"error": "Valid JSON data is required"}), 400

    url = data.get("url")

    if not isinstance(url, str) or not url.strip():
        return jsonify({"error": "URL is required"}), 400

    url = url.strip()

    # Encrypt URL before storing it
    encrypted_url = encrypt_data(url)

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scan_history (url, status)
        VALUES (?, ?)
    """, (encrypted_url, "PENDING"))

    scan_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return jsonify({
        "message": "URL received and stored successfully!",
        "scan_id": scan_id,
        "received_url": url,
        "status": "PENDING"
    }), 200


# Retrieve scan history

@app.route("/api/history", methods=["GET"])
def get_scan_history():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM scan_history
        ORDER BY scanned_at DESC
    """)

    records = cursor.fetchall()
    connection.close()

    history = []

    for record in records:
        scan = dict(record)

        try:
            scan["url"] = decrypt_data(scan["url"])
        except Exception:
            scan["url"] = "[Unable to decrypt URL]"

        history.append(scan)

    return jsonify({
        "status": "success",
        "total_scans": len(history),
        "history": history
    }), 200

# Update scan status
@app.route("/api/scan/<int:scan_id>/status", methods=["PUT"])
def update_scan_status(scan_id):

    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({"error": "Valid JSON data is required"}), 400

    status = data.get("status")

    allowed_statuses = ["SAFE", "SUSPICIOUS", "MALICIOUS"]

    if status not in allowed_statuses:
        return jsonify({"error": "Invalid scan status"}), 400

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE scan_history
        SET status = ?
        WHERE id = ?
    """, (status, scan_id))

    updated = cursor.rowcount

    connection.commit()
    connection.close()

    if updated == 0:
        return jsonify({"error": "Scan record not found"}), 404

    return jsonify({
        "message": "Scan status updated successfully",
        "scan_id": scan_id,
        "status": status
    }), 200


# ML model status
@app.route("/api/model/status", methods=["GET"])
def model_status():

    status = get_model_status()

    return jsonify({
        "message": "CyberShield ML model status",
        "model_loaded": status["loaded"],
        "model_available": status["model_available"]
    }), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
