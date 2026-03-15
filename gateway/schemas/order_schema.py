from pydantic import BaseModel
from typing import List

class OrderItemCreate(BaseModel):
  quantity: int
  unit_price: float


class OrderCreate(BaseModel):
  items: List[OrderItemCreate]
  model_config = {
    "json_schema_extra": {
      "example": {
        "items": [
          {"quantity": 2, "unit_price": 19.99},
          {"quantity": 1, "unit_price": 9.99},
        ]
      }
    }
  }