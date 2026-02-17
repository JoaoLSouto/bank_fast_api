from pydantic import BaseModel, Field


class AccountIn(BaseModel):
    user_id: int = Field(gt=0)
