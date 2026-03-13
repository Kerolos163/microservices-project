from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from config import get_db
from models import User
from fastapi_jwt_auth import AuthJWT


users_router = APIRouter(
  prefix="/users",
  tags=["users"],
)


@users_router.get("/{user_id}", status_code=status.HTTP_200_OK)
def get_user(user_id: int, db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
  try:
    Authorize.jwt_required()
  except Exception:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail={
        "status": "fail",
        "message": "Missing or invalid token",
      },
    )

  user = db.query(User).filter(User.id == user_id).first()
  if not user:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail={
        "status": "fail",
        "message": "User not found",
      },
    )

  return {
    "status": "success",
    "data": {
      "id": user.id,
      "userName": user.userName,
      "email": user.email,
    },
  }

