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

address_dict = {'city': 'Noida', 'state': 'UP', 'pin': '201009'}
address1 = Address(**address_dict)

patient_dict = {
    'name': 'Babloo',
    'gender': 'male',
    'age': 35,
    'address': address1
}

patient1 = Patient(**patient_dict)
# Export only specific fields (and nested fields) to a Python dictionary
# Use a dictionary with 'name': True when mixing top-level and nested fields
temp = patient1.model_dump(include={'name': True, 'address': {'city', 'state'}})

print(temp)        # Output: {'name': 'Babloo', 'address': {'city': 'Noida', 'state': 'UP'}}
print(type(temp))  # Output: <class 'dict'>
