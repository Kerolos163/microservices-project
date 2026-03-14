from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from schemas import order_schema
from services import orders_service
from utils import publish_event

async def create_order(payload: order_schema.OrderCreate, db: Session, current_user: dict):
  order = orders_service.create_order(payload, db, current_user)
  await publish_event(
        "order.created", 
        payload= {
          "order_id": order.id,
          "user_id":  current_user.get("user_id"),
          "total":    order.total_amount,
        }
      )
  return {
    "status": "success",
    "data": order,
  }


def get_order(order_id: int, db: Session):
  order = orders_service.get_order(order_id, db)
  if not order:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail={
        "status": "fail",
        "message": "Order not found",
      },
    )

  return {
    "status": "success",
    "data": order,
  }

