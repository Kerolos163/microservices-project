from pydantic import BaseModel, EmailStr
from typing import Optional

class Login(BaseModel):
  email: str
  password: str


class SignUp(BaseModel):
  id : Optional[int] = None
  userName : str
  email : EmailStr
  password : str
  
  class Config:
    orm_mode = True
    schema_extra = {
      "example": {
        "userName": "Wesso",
        "email": "Wesso@gmail.com",
        "password": "password"
      }
    }

class signup_response(BaseModel):
  id : int
  userName : str
  email : EmailStr