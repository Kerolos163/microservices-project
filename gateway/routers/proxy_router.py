from fastapi import APIRouter, Request, Depends, HTTPException, status
from fastapi.responses import Response
from middleware import get_current_user
import httpx
from dotenv import load_dotenv
import os

dotenv_path = os.path.join(os.path.dirname(__file__), "../.env")
load_dotenv(dotenv_path) #! load environment variables


SERVICES = {
  "auth": os.getenv("USER_SERVICE_URL"),
  "orders": os.getenv("ORDER_SERVICE_URL"),
}

PUBLIC_ROUTES = [
  "/auth/register",
  "/auth/login",
]

proxy_router = APIRouter()

async def forward_request(request: Request, target_url: str, current_user: dict = None) -> Response:
  """
  Forward the incoming request to the target service.
  Copies method, headers, body, and query params.
  """

  body = await request.body()

  headers = dict(request.headers)
  # inject user info so services don't need to decode JWT
  if current_user:
    headers["X-User-Id"] = str(current_user.get("user_id"))
    headers["X-User-Email"] = str(current_user.get("email"))

  try:
    async with httpx.AsyncClient() as client:
      response = await client.request(
        method=request.method,
        url=target_url,
        headers=headers,
        content=body,
        params=request.query_params,
        timeout=10.0
      )
    return Response(
      content=response.content,
      status_code=response.status_code,
      headers=dict(response.headers),
    )
  except httpx.TimeoutException:
    raise HTTPException(
      status_code=status.HTTP_504_GATEWAY_TIMEOUT,
      detail="Service timed out"
    )
  except httpx.RequestError:
    raise HTTPException(
      status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
      detail="Service unavailable"
    )

@proxy_router.api_route( "/auth/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"] )
async def auth_public_proxy(path: str, request: Request):
  """
  Forward all /auth/* requests to user-service.
  No token required — handles register & login.
  """
  target_url = f"{SERVICES['auth']}/auth/{path}"
  return await forward_request(request, target_url)


@proxy_router.api_route( "/orders/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"] )
async def orders_proxy( path: str, request: Request, current_user: dict = Depends(get_current_user) ):
  """
  Forward all /orders/* requests to order-service.
  Token required — gateway verifies once, passes user info via headers.
  """
  target_url = f"{SERVICES['orders']}/orders/{path}"
  return await forward_request(request, target_url, current_user)