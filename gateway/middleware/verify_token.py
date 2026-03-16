from fastapi import Depends, HTTPException, status
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException

def get_current_user(auth: AuthJWT = Depends()) -> dict:
  try:
    auth.jwt_required()
  except AuthJWTException as e:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail=e.message
    )

  return auth.get_raw_jwt()