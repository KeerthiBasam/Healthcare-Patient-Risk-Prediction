from pydantic import BaseModel


class PatientCreate(BaseModel):
    name: str
    age: int
    pregnancies: int
    glucose: float
    blood_pressure: float
    skin_thickness: float
    insulin: float
    bmi: float
    diabetes_pedigree_function: float


class PatientResponse(PatientCreate):
    id: int

    class Config:
        from_attributes = True


class PredictionResponse(BaseModel):
    patient_id: int
    prediction: int
    risk_level: str
    summary: str | None = None