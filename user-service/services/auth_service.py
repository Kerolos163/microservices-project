from schemas import Auth_Schema
from sqlalchemy.orm import Session
from models import User
from werkzeug.security import generate_password_hash, check_password_hash 
from fastapi import HTTPException, status, Depends
from fastapi_jwt_auth import AuthJWT

def signup(userName: str, email: str, password: str):
  new_user = User(
    userName=userName,
    email=email,
    password=generate_password_hash(password)
  )
  return new_user

def login(password:str, db_user:User, auth: AuthJWT = AuthJWT()):
  mateched_password = check_password_hash(db_user.password, password)
  if not mateched_password:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = {
      "status": "fail",
      "message": "User with this email already exists"
    })
  
  access_token = auth.create_access_token(subject = db_user.email,user_claims = {"user_id": db_user.id, "userName": db_user.userName, "email": db_user.email})
  return {
    "status": "success",
    "data": {
      "id": db_user.id,
      "userName": db_user.userName,
      "email": db_user.email,
      "token": access_token
    }
  }