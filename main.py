from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


class Patient(BaseModel):
    id : Annotated[str, Field(..., description="Unique identifier for the patient", example="P001")]
    name : Annotated[str, Field(..., description="Name of the patient", example="John Doe")]
    city: Annotated[str, Field(..., description="City of residence of the patient", example="New York")]
    age : Annotated[int, Field(..., gt=0, lt=120, description="Age of the patient in years", example=30)]
    gender : Annotated[Literal['male', 'female', 'other'], Field(..., description="Gender of the patient")]
    height : Annotated[float, Field(..., gt=0, description="Height of the patient in meters")]
    weight : Annotated[float, Field(..., gt=0, description="Weight of the patient in kilograms")]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif 18.5 <= self.bmi < 25:
            return 'Normal weight'
        elif 25 <= self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'
        
class patient_update(BaseModel):
    name: Annotated[Optional[str], Field(default = None)]
    city: Annotated[Optional[str], Field(default = None)]
    age: Annotated[Optional[int], Field(default = None, gt=0, lt=120)]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default = None)]
    height: Annotated[Optional[float], Field(default = None, gt=0)]
    weight: Annotated[Optional[float], Field(default = None, gt=0)] 


def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)


@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")


@app.get("/api")
def hello():
    return {'message': "Patient Managment system API"}


@app.get("/about")
def about():
    return {'message' : "A fully functional API to manage your patient records"}


@app.get("/view")
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id : str = Path(..., description="ID of the Patient in DB", example="P001")):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code = 404, detail = "Patient not found")


@app.get('/sort')
def sort_patients(sort_by : str = Query(..., description='Patients can be sorted on the basis of heigth, weight or BMI'), order : str = Query('asc', description='Patients can be sorted in asc or desc order')):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code = 400, detail = f'Invalid field , Select from {valid_fields}')
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code = 400, detail = 'Invalid order, select from asc or desc')
    
    sort_order = True if order == 'desc' else False

    data = load_data()

    sorted_data = sorted(data.values(), key = lambda x : x.get(sort_by, 0), reverse=sort_order)

    return sorted_data


@app.post('/create')
def create_patient(patient : Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code = 400, detail = "Patient with this ID already exists")
    
    data[patient.id] = patient.model_dump(exclude=['id'])

    save_data(data)
    return JSONResponse(content={'message': 'Patient created successfully'}, status_code=201)


@app.put('/update/{patient_id}')
def update_patient(patient_id : str, patient : patient_update):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code = 404, detail = "Patient not found")
    
    existing_patient_data = data[patient_id]

    updated_patient_data = patient.model_dump(exclude_unset=True)

    for key, value in updated_patient_data.items():
        existing_patient_data[key] = value
     
    existing_patient_data['id'] = patient_id
    patient_pydantic_obj = Patient(**existing_patient_data)

    data[patient_id] = patient_pydantic_obj.model_dump(exclude=['id'])

    save_data(data)

    return JSONResponse(content={'message': 'Patient updated successfully'}, status_code=200)


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id : str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code = 404, detail = "Patient not found")
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(content={'message': 'Patient deleted successfully'}, status_code=200)
