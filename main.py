from fastapi import FastAPI,Query
import json

app=FastAPI()

def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f)
    return data    

@app.get("/")
def hello():
    return {"message": "patient Management system API"}


@app.get('/about')
def about():
    return {"message": "A Fully functional patient management system API built with FastAPI."}


@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def get_patient(patient_id: str):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail='Patient not found')


@app.get('/sort')
def sort_patient(sort_by: str=Query(...,description='Sort on the basis of height,weight,bmi'),order:str=Query('asc',description='sort in asc or dsc order')):
     valid_feilds=['height','weight','bmi']

     if sort_by not in valid_feilds:
        raise HTTPException(status_code=400,details=f'Invalid field select from {valid_fields}')

     if order not in ['asc','dsc']:
        raise HTTPException(status_code=400,details='Invalid order select between asc and desc') 


    data=load_data()

    sorted_data= sorted(data.values(), kry=lambda x: x.get(sort_by,0),reverse=sort_order)

    return sorted_data



