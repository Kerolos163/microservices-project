from schemas import Auth_Schema
from sqlalchemy.orm import Session
from models import User
from werkzeug.security import generate_password_hash
from fastapi import HTTPException,status

def signup(userName: str, email: str, password: str):
  new_user = User(
    userName=userName,
    email=email,
    password=generate_password_hash(password)
  )
  return new_user