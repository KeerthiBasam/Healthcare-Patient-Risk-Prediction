import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from preprocess import load_data, prepare_features

DATA_PATH = "ml/diabetes.csv"
MODEL_PATH = "ml/model.pkl"
SCALER_PATH = "ml/scaler.pkl"


def train():
    df = load_data(DATA_PATH)
    X, X_scaled, y, scaler = prepare_features(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print("Accuracy:", acc)
    print(classification_report(y_test, y_pred))

    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print("Model and scaler saved successfully.")


if __name__ == "__main__":
    train()