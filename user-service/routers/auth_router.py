from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from config import get_db
from controllers import auth_controller
from schemas import Auth_Schema

auth_router = APIRouter(
  prefix="/auth",
  tags=["auth"]
)

@auth_router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup(auth: Auth_Schema.SignUp ,db: Session = Depends(get_db)):
  return auth_controller.signup(auth, db)