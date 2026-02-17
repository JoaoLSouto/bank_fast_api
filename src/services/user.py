from passlib.context import CryptContext
from sqlalchemy import select

from src.database import database
from src.models.user import users
from src.exceptions import UserNotFoundError, InvalidCredentialsError

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


class UserService:
    async def create(self, username: str, password: str) -> dict:
        hashed_password = hash_password(password)
        query = users.insert().values(
            username=username, hashed_password=hashed_password
        )
        user_id = await database.execute(query)
        query = users.select().where(users.c.id == user_id)
        return await database.fetch_one(query)

    async def get_by_username(self, username: str) -> dict | None:
        query = users.select().where(users.c.username == username)
        return await database.fetch_one(query)

    async def authenticate(self, username: str, password: str) -> dict:
        user = await self.get_by_username(username)
        if user is None or not verify_password(password, user["hashed_password"]):
            raise InvalidCredentialsError("Invalid username or password")
        return user
