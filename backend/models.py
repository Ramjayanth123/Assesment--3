from sqlalchemy import String,Integer, Float , Column , Date , Time
from database import Base

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer , primary_key=True , index=True)
    username = Column(String, index= True, unique=True)
    password = Column(String)
    age = Column(Integer)

class Workouts(Base):
    __tablename__ = "workouts"
    id = Column(Integer , primary_key=True, index=True)
    plan_name = Column(String,unique=True)
    date = Column(Date)
    exercises = Column(String, unique=True)
    duration = Column(Time)

class Nutrition(Base):
    __tablename__="nutrition"
    id = Column(Integer , unique=True, primary_key=True)
    meals = Column(String)
    calories = Column(Integer)
    macros = Column(String)

class Progress(Base):
    __tablename__ = "progress"
    id = Column(Integer , unique=True, primary_key=True)
    