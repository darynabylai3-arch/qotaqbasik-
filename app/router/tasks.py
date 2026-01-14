from fastapi import APIRouter, HTTPException
from ..schemas import TakeParameters,Response


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post('/',response_model = Response)
def calculate_calories(qotaqbasik:TakeParameters):
    if qotaqbasik.gender == "male":
        BMR = 10*qotaqbasik.weight + 6.25*qotaqbasik.height - 5*qotaqbasik.age+5
    if qotaqbasik.gender =="female":
        BMR = 10*qotaqbasik.weight + 6.25*qotaqbasik.height - 5*qotaqbasik.age-161
    
    return {"calories":BMR}
    
