from fastapi import Request, HTTPException, status
from fastapi.responses import Response
import httpx
import os

SERVICES = {
  "auth": os.getenv("USER_SERVICE_URL"),
  "orders": os.getenv("ORDER_SERVICE_URL"),
}

async def forward_request(
  request: Request, target_url: str, current_user: dict = None
) -> Response:
  """Forward the incoming request to the target service."""

  body = await request.body()

  headers = dict(request.headers)
  
  if current_user:
    headers["X-User-Id"] = str(current_user.get("user_id"))
    headers["X-User-Name"] = str(current_user.get("userName"))
    headers["X-User-Email"] = str(current_user.get("email"))

  try:
    async with httpx.AsyncClient() as client:
      response = await client.request(
        method=request.method,
        url=target_url,
        headers=headers,
        content=body,
        params=request.query_params,
        timeout=10.0,
        follow_redirects=True,
      )
    return Response(
      content=response.content,
      status_code=response.status_code,
      headers=dict(response.headers),
    )
  except httpx.TimeoutException:
    raise HTTPException(
      status_code=status.HTTP_504_GATEWAY_TIMEOUT,
      detail="Service timed out",
    )
  except httpx.RequestError as e:
    raise HTTPException(
      status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
      detail=f"Service unavailable: {str(e)}",
    )

