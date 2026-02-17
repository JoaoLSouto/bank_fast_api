from pydantic import AwareDatetime, BaseModel, NaiveDatetime


class UserOut(BaseModel):
    id: int
    username: str
