from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    #mode will help to provide data before or after type conversion
    #apply data validation with multiple fields(whole pydantic model) with model_validation
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.weight)
    print("Data inserted")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print("Data Updated")

patient_info = {'name':'nitin', 'email': 'abc@icici.com', 'age':65, 'weight':76.8, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'1234565', 'emergency': '324343'}}

#pydantic object
patient1 = Patient(**patient_info)
insert_patient_data(patient1)