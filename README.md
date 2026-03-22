# 🏥 Healthcare Patient Risk Prediction & AI Summary System

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![ML](https://img.shields.io/badge/ML-Scikit--learn-orange)
![LLM](https://img.shields.io/badge/LLM-Ollama-purple)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## 📌 Overview

This project is an end-to-end healthcare application that predicts patient diabetes risk using Machine Learning and generates human-readable summaries using an LLM (Ollama).

It demonstrates a **real-world backend system** combining:

* Data preprocessing & feature engineering
* Machine learning model deployment
* REST API development using FastAPI
* LLM integration for explainability
* Automated testing & CI/CD

---

## 🎯 Features

* Patient CRUD APIs
* Feature engineering on healthcare dataset
* ML-based diabetes risk prediction
* SQLite database integration
* AI-generated patient-friendly summaries using Ollama
* Automated testing using pytest
* CI/CD pipeline using GitHub Actions
* Production-style FastAPI backend

---

## 🧠 Tech Stack

* Python
* FastAPI
* SQLite, SQLAlchemy
* Scikit-learn
* Pandas, NumPy
* Ollama (Gemma 2B) + LangChain
* Uvicorn, Pydantic
* Pytest, GitHub Actions

---

## 📊 Dataset

Pima Indians Diabetes Dataset used for binary classification.

---

## ⚙️ ML Workflow

1. Data Cleaning
2. Feature Engineering
3. Feature Scaling
4. Model Training
5. Model Saving

---

## 🔄 Architecture

Dataset → Preprocessing → Feature Engineering → ML Model → FastAPI → Prediction → LLM → Output

---

## 🚀 API Endpoints

POST /patients
GET /patients
GET /patients/{patient_id}
POST /predict/{patient_id}

---

## 📸 Screenshots

![Swagger UI](screenshots/swagger-ui.png)
![Prediction Response](screenshots/predict-response.png)
![Test Output](screenshots/test-results.png)

---

## 🧪 Example Request

```json
{
  "name": "John Doe",
  "age": 52,
  "pregnancies": 2,
  "glucose": 165,
  "blood_pressure": 88,
  "skin_thickness": 30,
  "insulin": 150,
  "bmi": 33.4,
  "diabetes_pedigree_function": 0.67
}
```

---

## 📤 Example Response

```json
{
  "patient_id": 1,
  "prediction": 1,
  "risk_level": "High",
  "summary": "The patient shows indicators associated with elevated diabetes risk..."
}
```

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```
git clone https://github.com/your-username/healthcare-patient-risk-ai.git
cd healthcare-patient-risk-ai
```

### 2. Create Virtual Environment

```
python -m venv myenv
myenv\\Scripts\\activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Setup Ollama

```
ollama pull gemma:2b
ollama run gemma:2b
```

### 5. Train Model

```
python ML/train_model.py
```

### 6. Run FastAPI

```
uvicorn app.main:app --reload
```

### 7. Open API Docs

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Running Tests

Run tests:

```
python -m pytest -v
```

Run with coverage:

```
python -m pytest --cov=app --cov-report=term-missing
```

---

## ⚙️ Pytest Configuration

Create `pytest.ini`:

```
[pytest]
pythonpath = .
testpaths = tests
```

---

## 🔁 CI/CD (GitHub Actions)

Location:

```
.github/workflows/tests.yml
```

Runs automatically on:

* Push
* Pull Request

---

## 🐳 Docker Setup

### Build

```
docker build -t healthcare-patient-risk-ai .
```

### Run

```
docker run -p 8000:8000 healthcare-patient-risk-ai
```

---

## 🔐 Environment Variables (Optional)

You can externalize configs:

```
DATABASE_URL=sqlite:///./healthcare.db
OLLAMA_BASE_URL=http://localhost:11434
```

---

## 🧪 cURL Testing (Optional)

Create patient:

```
curl -X POST http://127.0.0.1:8000/patients -H "Content-Type: application/json" -d "{...}"
```

Predict:

```
curl -X POST http://127.0.0.1:8000/predict/1
```

---

## ⚠️ Troubleshooting

* Import errors → run pytest from project root
* Ollama not responding → ensure it is running
* Model not found → run training step
* Port conflict → change uvicorn port

---

## 🔥 Highlights

* End-to-end ML + Backend + LLM system
* Real-world healthcare use case
* CI/CD + testing included
* Production-style architecture

---

## 👨‍💻 Author

Keerthi Basam
Python Developer | GenAI Enthusiast

---

## ⭐ License

For learning and demonstration purposes.
