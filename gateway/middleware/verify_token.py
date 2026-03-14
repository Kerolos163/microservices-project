from fastapi import Depends, HTTPException, status
from fastapi_jwt_auth import AuthJWT

def get_current_user(auth: AuthJWT = Depends()) -> dict:
  print(auth.get_raw_jwt());
  
  try:
    auth.jwt_required()  
  except Exception as e:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid Token",
    )
  
  return auth.get_raw_jwt()