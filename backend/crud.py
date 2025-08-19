from database import Base
from sqlalchemy.orm import Session , Depends
import models,schemas

Base.metadata.create_all(
    db = Session
)

def get_db(db : Session):
    try :
        yield db
    finally:
        return
    
def create_workout(db :Session = Depends(get_db),workout :.Workouts ):
    db_workout = models.Workouts(
        id = workout.id,
        plan_name  = workout.plan_name,
        exercises = workout.exercises
    )
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db

def get_workout(db : Session = Depends(get_db)):
    db.query()


