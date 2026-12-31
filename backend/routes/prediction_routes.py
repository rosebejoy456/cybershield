
from flask import Blueprint, jsonify, request

from services.url_validator import validate_url
from services.ml_services import predict_url, get_model_status

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/api/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    # Check JSON input
    if not data or not isinstance(data, dict):
        return jsonify({
            "error": "Valid JSON data is required"
        }), 400

    # Get URL
    url = data.get("url")

    if not isinstance(url, str) or not url.strip():
        return jsonify({
            "error": "URL is required"
        }), 400

    url = url.strip()

    # Validate URL
    is_valid, message = validate_url(url)

    if not is_valid:
        return jsonify({
            "status": "error",
            "message": message,
            "prediction": None
        }), 400

    # Check ML model availability
    status = get_model_status()

    if not status["loaded"]:
        return jsonify({
            "status": "pending",
            "message": "ML model is not available yet.",
            "url": url,
            "prediction": None
        }), 503

    # Generate prediction
    try:
        prediction = predict_url(url)

        return jsonify({
            "status": "success",
            "url": url,
            "prediction": prediction
        }), 200

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Prediction failed.",
            "prediction": None
        }), 500
