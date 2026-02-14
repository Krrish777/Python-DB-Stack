from pydantic import BaseModel, EmailStr, Field, AnyUrl
from typing import List, Optional, Annotated, Dict

class Patient(BaseModel):
    name: Annotated[str, Field(title="Full Name", max_length=100, description="The patient's full name.")]
    age: Annotated[int, Field(gt=0, lt=130, description="The patient's age in years.")]
    email: Annotated[EmailStr, Field(description="The patient's email address.")]
    website: Optional[Annotated[AnyUrl, Field(description="The patient's personal website.")]] = None
    married: Annotated[bool, Field(description="Marital status of the patient.")]
    symptoms: Annotated[List[str], Field(description="List of symptoms reported by the patient.")]
    medical_history: Optional[Annotated[Dict[str, str], Field(description="A dictionary of past medical conditions and their details.")]] = None
    
def update_patient_data(patient: Patient):
    print("Patient Data Updated:")
    print(patient.name)
    print(patient.age)
    print(patient.symptoms)
    print(patient.married)
    print('updated')  
    
    
patient_info = {
    "name": "John Doe",
    "age": 45,
    "email": "john.doe@example.com",
    "website": "http://johndoe.com",
    "married": True,
    "symptoms": ["cough", "fever"],
    "medical_history": {"diabetes": "Type 2 diabetes diagnosed in 2015"}
}
patient = Patient(**patient_info)
update_patient_data(patient)