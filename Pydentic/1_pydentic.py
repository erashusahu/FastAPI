from pydantic import BaseModel, Field
from typing import List,Dict

class Patient(BaseModel):
    name:str
    age:int
    weight:float= Field(...,gt=0)
    married:bool
    allergies:List[str]
    conatct_details: Dict[str,str]

def insert_patient_data(patient):
    
    print(patient.name)
    print(patient.age)
    print('inserted')

patient_info= {'name':'John Doe', 'age':30, 'weight':70.5, 'married':True, 'allergies':['pollen','nuts'], 'conatct_details':{'email':'abc@gmial.com','phone':'1234567890'}}
patient1 = Patient(**patient_info)
insert_patient_data(patient1)
        