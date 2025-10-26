from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '213233'}

address1 = Address(**address_dict)

#this is nested pydantic model  method
patient_dict = {'name': 'abc', 'gender':'male', 'age':34, 'address': address1}

patient1 = Patient(**patient_dict)

#i can export in the form of dict
temp = patient1.model_dump(include=['name', 'gender'])  #i can use ('include & exclude) to export the required field
print(temp)
print(type(temp))

#i can export in the form of json
temp = patient1.model_dump_json()
print(temp)
print(type(temp))