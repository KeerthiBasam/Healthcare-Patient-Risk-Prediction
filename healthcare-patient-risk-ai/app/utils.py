import numpy as np
import pandas as pd

# Columns where 0 is invalid (treated as missing)
ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Replace invalid 0 values with NaN and fill with median.
    """
    df = df.copy()

    # Replace 0 with NaN
    df[ZERO_AS_MISSING] = df[ZERO_AS_MISSING].replace(0, np.nan)

    # Fill missing values with median
    df.fillna(df.median(), inplace=True)

    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create new features to improve model performance.
    """
    df = df.copy()

    # Interaction features
    df["BMI_Age"] = df["BMI"] * df["Age"]
    df["Glucose_BMI"] = df["Glucose"] * df["BMI"]

    return df


def prepare_input(patient_dict: dict) -> pd.DataFrame:
    """
    Convert API input into DataFrame and apply preprocessing.
    """
    df = pd.DataFrame([patient_dict])

    df = clean_data(df)
    df = engineer_features(df)

    return df


def get_risk_level(prediction: int, glucose: float, bmi: float) -> str:
    """
    Convert model output into human-readable risk level.
    """
    if prediction == 1 and glucose > 150 and bmi > 30:
        return "High"
    elif prediction == 1:
        return "Medium"
    else:
        return "Low"