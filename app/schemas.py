from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel
from app.models import PostBase, UserBase


# ---- User schemas ----
class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: int


# ---- Post schemas ----
class PostCreate(PostBase):
    pass


class PostRead(PostBase):
    id: int
    created_at: datetime
    author_id: Optional[int]


class PostReadWithAuthor(PostRead):
    author: Optional[UserRead] = None


class PostUpdate(SQLModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None