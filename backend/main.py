from fastapi import FastAPI
import schemas, models
app = FastAPI()

@app.get('/workouts' , response_model=schemas.WorkoutRetrive)
def get_workouts()