from fastapi import FastAPI

app = FastAPI()
@app.get('/')
async def hello():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}