from fastapi import FastAPI, Request, APIRouter, status
from fastapi.middleware.cors import CORSMiddleware
from middleware import global_exception_handler
from fastapi.responses import JSONResponse
from fastapi_jwt_auth import AuthJWT
from routers import proxy_router
from schemas import Settings
import os

app = FastAPI( title="API Gateway" )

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

app.add_exception_handler(status.HTTP_500_INTERNAL_SERVER_ERROR, global_exception_handler)

app.include_router( proxy_router )