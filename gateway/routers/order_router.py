from fastapi import APIRouter, Request, Depends, HTTPException, status, Body
from schemas import OrderItemCreate, OrderCreate
from fastapi.security import HTTPBearer
from middleware import get_current_user
from utils import forward_request, SERVICES

order_router = APIRouter()

bearer_scheme = HTTPBearer(auto_error=False)

@order_router.post(
  "/orders",
  tags=["Orders"],
  summary="Create a new order",
  status_code=201,
)
async def create_order(
  request: Request,
  body: OrderCreate = Body(...),
  current_user: dict = Depends(get_current_user),
  _token: str = Depends(bearer_scheme),
):
  """Place a new order. Forwarded to **Order-Service**."""
  return await forward_request(request, f"{SERVICES['orders']}/orders/", current_user)

@order_router.get(
  "/orders/{order_id}",
  tags=["Orders"],
  summary="Get a single order by ID",
)
async def get_order(
  order_id: int,
  request: Request,
  current_user: dict = Depends(get_current_user),
  _token: str = Depends(bearer_scheme),
):
  """Fetch order details. Forwarded to **Order-Service**."""
  return await forward_request(
    request, f"{SERVICES['orders']}/orders/{order_id}", current_user
  )
