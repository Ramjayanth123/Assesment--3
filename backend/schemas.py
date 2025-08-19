from models import Workouts,Users
from pydantic import BaseModel,EmailStr, Field , Date
from typing import List, Dict ,Annotated 
class User(BaseModel):
    id : int 
    username : str 
    email = EmailStr
    password : str
    age : int
    weight : float
    height : float
    goals : List[str]

class WorkoutBase(User):
    id : int
    user_id : super().id
    plan_name : str
    date : date
    exercises : List[str]

class WorkoutCreate(WorkoutBase):
    pass 
class WorkoutRetrive(WorkoutBase):
    id : int
    class Config:
        orm_mode = True
class WorkoutUpdate(WorkoutBase):
    pass 
class WorkoutDelete(WorkoutBase):
    pass 
