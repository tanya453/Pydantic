# BaseModel: The core Pydantic class used to create data models with automatic validation.
# EmailStr & AnyUrl: Specialized Pydantic types that validate email formats and valid URLs.
# Field: Used to add extra validation rules (like min/max values) and metadata (descriptions, examples).
from pydantic import BaseModel, EmailStr, AnyUrl, Field

# List, Dict, Optional: Standard Python typing tools for nested data structures.
# Annotated: Lets you attach metadata/validation rules (like Field) directly onto a standard type.
from typing import List, Dict, Optional, Annotated


# Define the data schema by inheriting from BaseModel
class Patient(BaseModel):

    # String field with a max length of 50 characters, plus API documentation metadata (title, description, examples)
    name: Annotated[
        str, 
        Field(
            max_length=50, 
            title='Name of the patient', 
            description='Give the name of the patient in less than 50 chars', 
            examples=['Babloo', 'Amit']
        )
    ]
    
    # Automatically checks that the input follows a valid email structure (e.g., user@domain.com)
    email: EmailStr
    
    # Automatically checks that the input is a valid URL (requires scheme like http:// or https://)
    linkedin_url: AnyUrl
    
    # Integer field that must be greater than 0 (gt=0) and less than 120 (lt=120)
    age: int = Field(gt=0, lt=120)
    
    # Float field > 0. 'strict=True' disables automatic type conversion (e.g., passing '75.2' as a string would fail)
    weight: Annotated[float, Field(gt=0, strict=True)]
    
    # Boolean field with a default value of None if omitted from input data
    # Note: In Pydantic v2, setting default=None without Optional[bool] still works if omitted, 
    # though Optional[bool] is safer if someone explicitly passes None.
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    
    # Optional list of strings. If provided, the list can contain at most 5 items (max_length=5). Defaults to None.
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    
    # A dictionary where both keys and values must be strings (required field since no default is set)
    contact_details: Dict[str, str]


# Function expecting a validated 'Patient' object as input
def update_patient_data(patient: Patient):
    # Access attributes directly using dot notation (instead of dictionary brackets like patient['name'])
    print(patient.name)       # Output: nitish
    print(patient.age)        # Output: 30 (converted from string '30' to integer 30)
    print(patient.allergies)  # Output: None (used default value since it wasn't in patient_info)
    print(patient.married)    # Output: None (used default value since it wasn't in patient_info)
    print('updated')


# Raw input dictionary (simulating incoming JSON or form data)
patient_info = {
    'name': 'babloo',
    'email': 'abc@gmail.com',
    'linkedin_url': 'http://linkedin.com/1322',
    'age': '30',              # Passed as a string, but Pydantic automatically converts it to int (30)
    'weight': 75.2,           # Must be a float/int (not a string) because strict=True is set
    'contact_details': {'phone': '2353462'}
}

# Unpack the dictionary (**patient_info) into the Patient model.
# Pydantic validates all fields right here; if any rule fails, it raises a ValidationError.
patient1 = Patient(**patient_info)

# Pass the validated Pydantic object into the function
update_patient_data(patient1)
