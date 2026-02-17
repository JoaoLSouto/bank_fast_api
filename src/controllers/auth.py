from fastapi import APIRouter, Depends, HTTPException, status

from src.schemas.user import UserCreate
from src.security import sign_jwt, login_required
from src.services.user import UserService
from src.exceptions import InvalidCredentialsError
from src.views.user import UserOut

router = APIRouter(prefix="/auth", tags=["auth"])
user_service = UserService()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate) -> dict:
    """Register a new user."""
    existing_user = await user_service.get_by_username(payload.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Username already exists"
        )

    await user_service.create(payload.username, payload.password)
    return {"message": "User registered successfully"}


@router.post("/token")
async def login(payload: UserCreate) -> dict:
    """Login and get access token."""
    try:
        user = await user_service.authenticate(payload.username, payload.password)
    except InvalidCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )

    token = sign_jwt(payload.username)
    return token
