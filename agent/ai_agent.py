from agent.predictor import predict
from agent.recommendation import kidney_recommendation
from agent.database import save_patient

def kidney_agent(name, age, features):

    prediction, confidence = predict(features)

    if prediction == 1:
        result = "CKD Detected"
    else:
        result = "No CKD Detected"

    recommendation = kidney_recommendation(prediction)

    save_patient(
        name,
        age,
        result,
        confidence,
        recommendation
    )

    return {
        "prediction": result,
        "confidence": confidence,
        "recommendation": recommendation
    }