from fastapi import FastAPI
from pydantic import BaseModel


class Numbers(BaseModel):
    x: float
    y: float


app = FastAPI()


@app.get("/add")
def add(numbers: Numbers):
    return numbers.x + numbers.y
