from schemas import Auth_Schema
from sqlalchemy.orm import Session
from services import auth_service
from models import User
from fastapi import HTTPException, status

def signup(auth: Auth_Schema.SignUp ,db: Session):
  existing_user = db.query(User).filter(User.email == auth.email).first()
  if existing_user:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = {
          "status": "fail",
          "message": "User with this email already exists"
        })
  created_user=auth_service.signup(auth.userName, auth.email, auth.password)
  db.add(created_user)
  db.commit()
  db.refresh(created_user)
  return {
    "status": "success",
    "data": {
      "id": created_user.id,
      "userName": created_user.userName,
      "email": created_user.email
    }
  }

def login(auth: Auth_Schema.Login, db: Session):
  existing_user = db.query(User).filter(User.email == auth.email).first()
  if not existing_user:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = {
      "status": "fail",
      "message": "User with this email does not exist"
    })

  return auth_service.login(auth.password, existing_user)