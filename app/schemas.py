from pydantic import BaseModel 
from enum import Enum

class Gender(str, Enum):
    male = "male"
    female = "female"

class TakeParameters(BaseModel):
    weight: float 
    height: float
    age: int
    gender : Gender


class Response(BaseModel): 
    calories : float 

class LoginRequest(BaseModel):
    username: str
    password: str

