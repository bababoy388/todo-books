from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str
    password: str
    email: str | None = None
    book: str | None = None