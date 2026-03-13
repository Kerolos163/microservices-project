from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from config import Base, engine
from routers import orders_router
from utils.error_handler import validation_exception_handler
from fastapi_jwt_auth import AuthJWT


app = FastAPI(title="Order Service")

@app.on_event("startup")
def on_startup():
  Base.metadata.create_all(bind=engine)

app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.include_router(orders_router)
