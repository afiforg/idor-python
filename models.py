from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str
    email: str


class Document(BaseModel):
    id: int
    owner_id: int
    title: str
    content: str

