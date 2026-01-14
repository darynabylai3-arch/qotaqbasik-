from fastapi import FastAPI
from app.router import tasks


app = FastAPI()

app.include_router(tasks.router)