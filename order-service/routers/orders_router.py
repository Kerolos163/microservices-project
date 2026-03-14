from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from config import get_db
from controllers import orders_controller
from schemas import order_schema
from middleware import get_current_user
from fastapi_jwt_auth import AuthJWT


orders_router = APIRouter(
  prefix="/orders",
  tags=["orders"],
)


@orders_router.post("/", status_code=status.HTTP_201_CREATED, response_model=order_schema.OrderRead)
async def create_order(payload: order_schema.OrderCreate, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
  result = await orders_controller.create_order(payload, db, current_user)
  return result["data"]


@orders_router.get("/{order_id}", status_code=status.HTTP_200_OK, response_model=order_schema.OrderRead)
async def get_order(order_id: int, db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
  result = orders_controller.get_order(order_id, db)
  return result["data"]

