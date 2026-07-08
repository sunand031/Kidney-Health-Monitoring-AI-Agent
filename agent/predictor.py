import joblib
import numpy as np

print("Loading model...")

model = joblib.load("models/best_model.pkl")

print("Model Loaded")

scaler = joblib.load("models/scaler.pkl")

print("Scaler Loaded")


def predict(features):

    features = np.array(features).reshape(1, -1)

    features = scaler.transform(features)

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    confidence = float(max(probability) * 100)

    return prediction, confidence