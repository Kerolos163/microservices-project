from typing import List, Optional
from pydantic import BaseModel


class OrderItemBase(BaseModel):
  quantity: int
  unit_price: float


class OrderItemCreate(OrderItemBase):
  pass


class OrderItemRead(OrderItemBase):
  id: int

  class Config:
    orm_mode = True


class OrderBase(BaseModel):
  user_id: int


class OrderCreate(OrderBase):
  items: List[OrderItemCreate]


class OrderRead(OrderBase):
  id: int
  total_amount: float
  status: str
  items: List[OrderItemRead]

  class Config:
    orm_mode = True

