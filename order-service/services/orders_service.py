from sqlalchemy.orm import Session
from models import Order, OrderItem
from schemas import order_schema
import os
from fastapi import HTTPException, status

def create_order(payload: order_schema.OrderCreate, db: Session, current_user: dict):

  total_amount = sum( item.quantity * item.unit_price for item in payload.items )

  order = Order(
    user_id=current_user["user_id"],
    total_amount=total_amount,
    status="PENDING",
  )
  db.add(order)
  db.flush()  #! get order.id before creating items

  for item in payload.items:
    db_item = OrderItem(
      order_id=order.id,
      quantity=item.quantity,
      unit_price=item.unit_price,
    )
    db.add(db_item)

  db.commit()
  db.refresh(order)
  return order


def get_order(order_id: int, db: Session) -> Order | None:
  return db.query(Order).filter(Order.id == order_id).first()

