from typing import Literal

from pydantic import BaseModel, Field, condecimal

Amount = condecimal(gt=0, max_digits=12, decimal_places=2)


class TransactionIn(BaseModel):
    type: Literal["deposit", "withdraw"] = Field(
        description="Transaction type: deposit or withdraw"
    )
    amount: Amount = Field(description="Transaction amount")
