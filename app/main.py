from fastapi import FastAPI
from app.router import tasks


app = FastAPI()

app.include_router(tasks.router)

from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
