from schemas import Auth_Schema
from sqlalchemy.orm import Session
from services import auth_service

def signup(auth: Auth_Schema.SignUp ,db: Session):
  return auth_service.signup(auth, db)