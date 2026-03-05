from functools import reduce

from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI(title="Math API", description="Simple arithmetic endpoints")


class NumbersInput(BaseModel):
    numbers: list[float]

    @field_validator("numbers")
    @classmethod
    def at_least_two(cls, v: list[float]) -> list[float]:
        if len(v) < 2:
            raise ValueError("At least two numbers are required")
        return v


class NumbersResult(BaseModel):
    result: float


@app.post("/add", response_model=NumbersResult)
def add(payload: NumbersInput) -> NumbersResult:
    """Return the sum of two or more numbers."""
    return NumbersResult(result=sum(payload.numbers))


@app.post("/multiply", response_model=NumbersResult)
def multiply(payload: NumbersInput) -> NumbersResult:
    """Return the product of two or more numbers."""
    return NumbersResult(result=reduce(lambda a, b: a * b, payload.numbers))
