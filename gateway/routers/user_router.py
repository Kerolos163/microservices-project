from fastapi import APIRouter, Request, Depends, HTTPException, status, Body
from schemas import Login, SignUp
from utils import forward_request, SERVICES

user_router = APIRouter()


@user_router.post(
  "/auth/signup",
  tags=["Auth"],
  summary="Register a new user",
  status_code=201,
)
async def register(request: Request, body: SignUp = Body(...)):
  """Create a new account. Forwarded to **User-Service**."""
  return await forward_request(request, f"{SERVICES['auth']}/auth/signup")


@user_router.post(
  "/auth/login",
  tags=["Auth"],
  summary="Login and receive JWT token",
)
async def login(request: Request, body: Login = Body(...)):
  """Authenticate and get a Bearer token. Forwarded to **User-Service**."""
  return await forward_request(request, f"{SERVICES['auth']}/auth/login")
