from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    #there new dynamic field is bmi with computed  field
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/ (self.height**2), 2)
        return  bmi

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.weight)
    print("Data inserted")

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    #here we need to call the function of new dynamic field
    print('BMI:', patient.bmi)
    print("Data Updated")

patient_info = {'name':'nitin', 'email': 'abc@icici.com', 'age':65, 'weight':76.8, 'height':1.56, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'1234565', 'emergency': '324343'}}

#pydantic object
patient1 = Patient(**patient_info)
update_patient_data(patient1)