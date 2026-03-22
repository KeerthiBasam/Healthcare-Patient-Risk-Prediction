import json
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = Ollama(
    model="gemma:2b",
    base_url="http://host.docker.internal:11434"
)

prompt = ChatPromptTemplate.from_template("""
You are a healthcare AI assistant.
Given patient data and predicted risk, generate a short, simple, non-diagnostic summary.

Patient details:
Name: {name}
Age: {age}
Glucose: {glucose}
Blood Pressure: {blood_pressure}
BMI: {bmi}
Predicted Risk Level: {risk_level}

Rules:
- Keep it under 80 words
- Use simple language
- Do not say it is a confirmed diagnosis
- Suggest consulting a healthcare professional
""")

parser = StrOutputParser()
chain = prompt | llm | parser


def generate_patient_summary(patient, risk_level: str) -> str:
    """
    Generate a human-readable summary of the patient's condition using LLM (Ollama).

    Parameters:
    - patient: Patient object containing clinical data
    - risk_level (str): Predicted risk level from ML model (Low / Medium / High)

    Returns:
    - str: LLM-generated summary or fallback message if error occurs
    """
    try:
        # Invoke the LLM chain with patient details
        # These values are passed into the prompt template
        return chain.invoke({
            "name": patient.name,
            "age": patient.age,
            "glucose": patient.glucose,
            "blood_pressure": patient.blood_pressure,
            "bmi": patient.bmi,
            "risk_level": risk_level,
        })

    except Exception as e:
        # Handle errors gracefully (e.g., Ollama crash, memory issue, timeout)
        # This prevents the entire API from failing
        print("LLM Error:", e)

        # Return fallback response instead of crashing API
        return "Summary generation failed. Please check system resources."

