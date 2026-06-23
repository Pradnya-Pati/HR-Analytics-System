import pandas as pd
import joblib

# Load trained model
model = joblib.load("model/model.pkl")

# Predict function
def predict_attrition(
    age,
    monthly_income,
    overtime,
    job_satisfaction
):

    # Encode overtime
    overtime_value = 1 if overtime == "Yes" else 0

    input_data = pd.DataFrame({
        "Age": [age],
        "MonthlyIncome": [monthly_income],
        "OverTime": [overtime_value],
        "JobSatisfaction": [job_satisfaction]
    })

    # ML prediction probability
    probability = model.predict_proba(
        input_data
    )[0][1]

    # Convert to percentage
    risk_score = round(probability * 100, 2)

    # =========================
    # SMART HR LOGIC
    # =========================

    if (
        overtime == "Yes"
        and job_satisfaction <= 2
        and monthly_income <= 40000
    ):

        result = "Likely to Leave"

        risk_score = max(risk_score, 75)

    else:

        if risk_score >= 50:
            result = "Likely to Leave"
        else:
            result = "Likely to Stay"

    return result, risk_score