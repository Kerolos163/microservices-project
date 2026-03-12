from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
  authJWT_secret_key: str= os.getenv("JWT_SECRET_KEY")
  authjwt_access_token_expires: int = 3600