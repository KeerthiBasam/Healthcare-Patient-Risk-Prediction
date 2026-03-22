import joblib
import pandas as pd

MODEL_PATH = "ml/model.pkl"
SCALER_PATH = "ml/scaler.pkl"

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)


def build_features(patient):
    data = {
        "Pregnancies": [patient.pregnancies],
        "Glucose": [patient.glucose],
        "BloodPressure": [patient.blood_pressure],
        "SkinThickness": [patient.skin_thickness],
        "Insulin": [patient.insulin],
        "BMI": [patient.bmi],
        "DiabetesPedigreeFunction": [patient.diabetes_pedigree_function],
        "Age": [patient.age],
    }
    df = pd.DataFrame(data)
    df["BMI_Age"] = df["BMI"] * df["Age"]
    df["Glucose_BMI"] = df["Glucose"] * df["BMI"]
    return df


def get_risk_level(prediction: int, glucose: float, bmi: float) -> str:
    if prediction == 1 and glucose > 150 and bmi > 30:
        return "High"
    if prediction == 1:
        return "Medium"
    return "Low"


def predict_patient_risk(patient):
    df = build_features(patient)
    X_scaled = scaler.transform(df)
    pred = int(model.predict(X_scaled)[0])
    risk = get_risk_level(pred, patient.glucose, patient.bmi)
    return pred, risk