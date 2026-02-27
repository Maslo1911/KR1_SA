from fastapi import FastAPI
from pydantic import BaseModel, field_validator
import models
import re
import pymorphy3

app = FastAPI()

feedbacks = []

morph = pymorphy3.MorphAnalyzer(lang='ru')

class Numbers(BaseModel):
    num1: int
    num2: int

class User1(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str
    message: str

    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if len(v) < 2 or len(v) > 50:
            raise ValueError('Имя должно быть от 2 до 50 символов')
        return v

    @field_validator('message')
    @classmethod
    def validate_message(cls, v):
        if len(v) < 10 or len(v) > 500:
            raise ValueError('Сообщение должно быть от 10 до 500 символов')

        forbidden_words = ['кринж', 'рофл', 'вайб']
        words = re.findall(r'\b[а-яё]+\b', v.lower())

        for word in words:
            parsed = morph.parse(word)[0]
            normal_form = parsed.normal_form
            if normal_form in forbidden_words:
                raise ValueError('Использование недопустимых слов')

        return v

user = models.User(name="Ваше Имя и Фамилия", id=1)

@app.post("/calculate")
async def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}

@app.get("/users")
async def get_users():
    return user

@app.post('/user')
async def post_user(user1: User1):
    is_adult = user1.age >= 18
    return {"name": user1.name, "age": user1.age, "is_adult": is_adult}

@app.post('/feedback')
async def post_feedback(feedback: Feedback):
    feedbacks.append({"name": feedback.name, "message": feedback.message})
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

@app.get("/feedbacks")
async def get_feedbacks():
    return feedbacks