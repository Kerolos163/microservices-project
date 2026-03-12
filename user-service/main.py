from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from schemas import Settings
from fastapi_jwt_auth import AuthJWT
from routers import auth_router
from utils import validation_exception_handler 

app = FastAPI()
app.add_exception_handler(RequestValidationError, validation_exception_handler)

@AuthJWT.load_config
def get_config():
  return Settings()

app.include_router(auth_router)
