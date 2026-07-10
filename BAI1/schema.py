from pydantic import BaseModel
from typing import TypeVar,Generic
from datetime import datetime


class DishModel(BaseModel):
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: str

class DishSchemaRequest(DishModel):
    pass

class DishSchemaResponse(DishModel):
    id: int
    
    model_config={"from_attributes": True}

class DishSchemaUpdate(BaseModel):
    calorie_count: int
    price: float
    status: str


    model_config = {
        "from_attributes":True
    }

T = TypeVar("T")

class APIResponse(BaseModel,Generic[T]):
    statusCode: int
    message: str
    error: str | None = None
    data: T | None = None
    path: str
    timestamp: datetime