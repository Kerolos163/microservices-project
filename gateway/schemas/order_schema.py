from pydantic import BaseModel
from typing import List

class OrderItemCreate(BaseModel):
  quantity: int
  unit_price: float


class OrderCreate(BaseModel):
  items: List[OrderItemCreate]