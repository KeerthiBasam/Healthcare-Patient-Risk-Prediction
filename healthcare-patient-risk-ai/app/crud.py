from sqlalchemy.orm import Session
from . import models, schemas


def create_patient(db: Session, patient: schemas.PatientCreate):
    db_patient = models.Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def get_patient(db: Session, patient_id: int):
    return db.query(models.Patient).filter(models.Patient.id == patient_id).first()


def get_all_patients(db: Session):
    return db.query(models.Patient).all()


def save_prediction(db: Session, patient_id: int, prediction: int, risk_level: str, summary: str | None = None):
    db_prediction = models.Prediction(
        patient_id=patient_id,
        prediction=prediction,
        risk_level=risk_level,
        summary=summary
    )
    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    return db_prediction