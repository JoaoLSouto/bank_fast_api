from databases.interfaces import Record

from src.database import database
from src.models.account import accounts


class AccountService:
    async def create(self, user_id: int) -> Record:
        query = accounts.insert().values(user_id=user_id, balance=0)
        account_id = await database.execute(query)
        query = accounts.select().where(accounts.c.id == account_id)
        return await database.fetch_one(query)

    async def read_all(self, user_id: int, limit: int, skip: int = 0) -> list[Record]:
        query = (
            accounts.select()
            .where(accounts.c.user_id == user_id)
            .limit(limit)
            .offset(skip)
        )
        return await database.fetch_all(query)

    async def read_by_id(self, account_id: int) -> Record | None:
        query = accounts.select().where(accounts.c.id == account_id)
        return await database.fetch_one(query)

    async def update_balance(self, account_id: int, balance: float) -> None:
        query = (
            accounts.update().where(accounts.c.id == account_id).values(balance=balance)
        )
        await database.execute(query)
