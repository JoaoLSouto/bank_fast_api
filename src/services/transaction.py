from databases.interfaces import Record

from src.database import database
from src.models.transaction import transactions
from src.models.account import accounts
from src.exceptions import InsufficientBalanceError


class TransactionService:
    async def create(self, account_id: int, tx_type: str, amount: float) -> Record:
        # Get account
        account_query = accounts.select().where(accounts.c.id == account_id)
        account = await database.fetch_one(account_query)

        if account is None:
            raise ValueError("Account not found")

        # Validate balance for withdrawals
        if tx_type == "withdraw" and account["balance"] < amount:
            raise InsufficientBalanceError("Insufficient balance for withdrawal")

        # Update balance
        new_balance = (
            account["balance"] + amount
            if tx_type == "deposit"
            else account["balance"] - amount
        )
        update_query = (
            accounts.update()
            .where(accounts.c.id == account_id)
            .values(balance=new_balance)
        )
        await database.execute(update_query)

        # Create transaction record
        insert_query = transactions.insert().values(
            account_id=account_id, type=tx_type, amount=amount
        )
        tx_id = await database.execute(insert_query)

        # Return transaction
        select_query = transactions.select().where(transactions.c.id == tx_id)
        return await database.fetch_one(select_query)

    async def read_all(
        self, account_id: int, limit: int, skip: int = 0
    ) -> list[Record]:
        query = (
            transactions.select()
            .where(transactions.c.account_id == account_id)
            .order_by(transactions.c.created_at.desc())
            .limit(limit)
            .offset(skip)
        )
        return await database.fetch_all(query)
