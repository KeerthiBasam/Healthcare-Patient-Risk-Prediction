# Import FastAPI utilities
from fastapi import FastAPI, Depends, HTTPException

# Import SQLAlchemy session type
from sqlalchemy.orm import Session

# Import database objects:
# Base -> base class for models
# engine -> DB connection engine
# get_db -> dependency to get DB session
from .database import Base, engine, get_db

# Import request/response schemas and CRUD functions
from . import schemas, crud

# Import ML prediction function
from .services.predict import predict_patient_risk

# Import LLM-based summary generator
from .services.llm_service import generate_patient_summary

# Create database tables if they do not already exist
Base.metadata.create_all(bind=engine)

# Create FastAPI application instance
app = FastAPI(title="Healthcare Patient Risk Prediction and AI Summary API")


# Home route to check whether API is running
@app.get("/")
def home():
    return {"message": "Healthcare API is running"}


# Create a new patient record
@app.post("/patients", response_model=schemas.PatientResponse)
def create_patient(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)


# Get all patient records
@app.get("/patients")
def list_patients(db: Session = Depends(get_db)):
    return crud.get_all_patients(db)


# Get a specific patient by ID
@app.get("/patients/{patient_id}", response_model=schemas.PatientResponse)
def get_patient(patient_id: int, db: Session = Depends(get_db)):
    patient = crud.get_patient(db, patient_id)
    
    # Raise error if patient does not exist
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    return patient


# Predict diabetes risk for a specific patient
@app.post("/predict/{patient_id}", response_model=schemas.PredictionResponse)
def predict_risk(patient_id: int, db: Session = Depends(get_db)):
    # Fetch patient from database
    patient = crud.get_patient(db, patient_id)
    
    # Raise error if patient is not found
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Use ML model to predict risk and risk level
    prediction, risk_level = predict_patient_risk(patient)

    # Use Ollama / LLM to generate human-readable summary
    summary = generate_patient_summary(patient, risk_level)

    # Save prediction result into database
    crud.save_prediction(
        db=db,
        patient_id=patient.id,
        prediction=prediction,
        risk_level=risk_level,
        summary=summary
    )

    # Return response to user
    return {
        "patient_id": patient.id,
        "prediction": prediction,
        "risk_level": risk_level,
        "summary": summary
    }