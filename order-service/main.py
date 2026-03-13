from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from config import Base, engine
from routers import orders_router
from utils.error_handler import validation_exception_handler
from fastapi_jwt_auth import AuthJWT
from schemas import Settings


app = FastAPI(title="Order Service")

@AuthJWT.load_config
def get_config():
  return Settings()

@app.on_event("startup")
def on_startup():
  Base.metadata.create_all(bind=engine)

app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.include_router(orders_router)
