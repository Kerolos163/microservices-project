from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from schemas import Settings
from fastapi_jwt_auth import AuthJWT
from routers import auth_router, users_router
from utils import validation_exception_handler
from config import Base, engine 

app = FastAPI(title="Auth Service")
app.add_exception_handler(RequestValidationError, validation_exception_handler)

@AuthJWT.load_config
def get_config():
  return Settings()

@app.on_event("startup")
def on_startup():
  Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(users_router)
