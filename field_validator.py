from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

#field validator work with single fields at a time
class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact: Dict[str, str]

    #so here i created a field validator for the custom emails
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value

    #with this field validator i will return name in capitalized form
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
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

patient_info = {'name':'nitin', 'email': 'abc@icici.com', 'age':22, 'weight':76.8, 'married': True, 'allergies': ['pollen', 'dust'], 'contact':{'phone':'1234565'}}

#pydantic object
patient1 = Patient(**patient_info)
insert_patient_data(patient1)