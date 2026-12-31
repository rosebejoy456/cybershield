
import os
import joblib
import pandas as pd

from services.url_feature_extractor import extract_url_features

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "phishing_model.pkl"
)

model = None


def load_model():

    global model

    if not os.path.exists(MODEL_PATH):
        print("ML model file not found. Waiting for Member 2.")
        return

    try:
        model = joblib.load(MODEL_PATH)
        print("CyberShield ML model loaded successfully!")

    except Exception as error:
        model = None
        print("Model loading failed:", error)


def get_model_status():

    return {
        "loaded": model is not None,
        "model_available": os.path.exists(MODEL_PATH)
    }


def predict_url(url):

    if model is None:
        raise RuntimeError("ML model is not loaded.")

    features = extract_url_features(url)

    feature_values = pd.DataFrame([features])

    prediction = model.predict(feature_values)[0]

    return str(prediction)
