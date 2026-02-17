import time
from typing import Annotated
from uuid import uuid4

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

from src.config import settings

SECRET = settings.secret_key
ALGORITHM = "HS256"


class AccessToken(BaseModel):
    sub: str
    exp: float
    iat: float


class JWTToken(BaseModel):
    access_token: str
    token_type: str = "bearer"


def sign_jwt(username: str) -> JWTToken:
    now = time.time()
    payload = {
        "sub": username,
        "exp": now + (settings.access_token_expire_minutes * 60),
        "iat": now,
    }
    token = jwt.encode(payload, SECRET, algorithm=ALGORITHM)
    return JWTToken(access_token=token)


async def decode_jwt(token: str) -> dict | None:
    try:
        decoded_token = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
        return decoded_token
    except Exception:
        return None


security = HTTPBearer()


async def login_required(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> str:
    token = credentials.credentials
    payload = await decode_jwt(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return payload.get("sub")
