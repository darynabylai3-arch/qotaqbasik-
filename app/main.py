from fastapi import FastAPI, HTTPException, Depends , Response
from pydantic import BaseModel
from app.router import tasks
from authx import AuthX, AuthXConfig

app = FastAPI()

# Сначала API роуты
app.include_router(tasks.router)

config = AuthXConfig(
    JWT_SECRET_KEY="your-secret-key",  # Change this in production!
    JWT_TOKEN_LOCATION=["cookies"],
    JWT_ACCESS_COOKIE_NAME="access_token"
)
auth = AuthX(config=config)
auth.handle_errors(app)

# Модель для данных логина
class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(credentials: LoginRequest, response: Response):
    if credentials.username == "1" and credentials.password == "1":
        token = auth.create_access_token(uid=credentials.username)

        response.set_cookie(
            key=config.JWT_ACCESS_COOKIE_NAME,
            value=token,
            httponly=True
        )

        return {"access_token": token}

    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/protected", dependencies=[Depends(auth.access_token_required)])
def protected():
    return {"data": "SUPERSECRET"}







#static files
from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")