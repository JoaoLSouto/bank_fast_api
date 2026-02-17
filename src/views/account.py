from decimal import Decimal

from pydantic import AwareDatetime, BaseModel, NaiveDatetime


class AccountOut(BaseModel):
    id: int
    user_id: int
    balance: Decimal
    created_at: AwareDatetime | NaiveDatetime


class TransactionOut(BaseModel):
    id: int
    account_id: int
    type: str
    amount: Decimal
    created_at: AwareDatetime | NaiveDatetime


class StatementOut(BaseModel):
    account: AccountOut
    transactions: list[TransactionOut]
