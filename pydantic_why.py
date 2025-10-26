from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

#create a pydantic model
#bydefault all the fields are required in pydantic model
class Patient(BaseModel):
    #type validation
    name: Annotated[str, Field(max_lenght=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    email: EmailStr     #this is builtin datatype in pydantic
    linkedin_url: AnyUrl  #this is also a builtin data type
    age: int = None  #we can also set default values
    weight: float = Field(gt=0, lt=100)
    married: Optional[bool]  = None #this is a optional field to set None Value
    allergies: List[str]   #two level validation to store only string values in List
    contact: Dict[str, str]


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

patient_info = {'name':'nitin', 'age':22, 'weight':76.8, 'married': True, 'allergies': ['pollen', 'dust'], 'contact':{'email':'123nitin@gmail.com', 'phone':'1234565'}}

#pydantic object
patient1 = Patient(**patient_info)
insert_patient_data(patient1)