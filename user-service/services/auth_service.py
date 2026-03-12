from schemas import Auth_Schema
from sqlalchemy.orm import Session
from models import User
from werkzeug.security import generate_password_hash
from fastapi import HTTPException,status

def signup(auth: Auth_Schema.SignUp ,db: Session):
  existing_user = db.query(User).filter(User.email == auth.email).first()
  if existing_user:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = {
          "status": "fail",
          "message": "User with this email already exists"
        })
  
  new_user = User(
    userName=auth.userName,
    email=auth.email,
    password=generate_password_hash(auth.password)
  )
  
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return {
        "status": "success",
        "data": {
            "id": new_user.id,
            "userName": new_user.userName,
            "email": new_user.email
        }
    }