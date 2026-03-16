from fastapi import FastAPI, Request, APIRouter, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from middleware import global_exception_handler
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException
from routers import user_router, order_router
from schemas import Settings
import os

tags_metadata = [
  {
    "name": "Auth",
    "description": "Register and Login — forwarded to **User-Service**. No token needed.",
  },
  {
    "name": "Orders",
    "description": "CRUD operations — forwarded to **Order-Service**. JWT Bearer token required.",
  },
]

app = FastAPI(
  title="API Gateway",
  description="Single entry-point that proxies requests to downstream micro-services.",
  version="1.0.0",
  openapi_tags=tags_metadata,
)

@AuthJWT.load_config
def get_config():
  return Settings()

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_credentials=True,   
  allow_methods=["*"],
  allow_headers=["*"],
)

app.add_exception_handler(AuthJWTException, global_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

app.include_router(user_router)
app.include_router(order_router)

def custom_openapi():
  if app.openapi_schema:
    return app.openapi_schema
  schema = get_openapi(
    title=app.title,
    version=app.version,
    description=app.description,
    routes=app.routes,
    tags=tags_metadata,
  )
  schema.setdefault("components", {}).setdefault("securitySchemes", {})["BearerAuth"] = {
    "type": "http",
    "scheme": "bearer",
    "bearerFormat": "JWT",
  }
  app.openapi_schema = schema
  return schema

app.openapi = custom_openapi