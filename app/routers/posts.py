from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_session
from app.core.auth import get_current_user
from app.models import Post
from sqlalchemy.orm import selectinload 
from app.schemas import PostCreate, PostRead, PostUpdate, PostReadWithAuthor

router = APIRouter(prefix="/posts", tags=["posts"])

@router.post("/", response_model=PostRead)
async def create_post(post: PostCreate, user_id: int = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    db_post = Post.model_validate(post, update={"author_id": user_id})
    session.add(db_post)
    await session.commit()
    await session.refresh(db_post)
    return db_post


@router.get("/", response_model=List[PostRead])
async def list_posts(offset: int = 0, limit: int = Query(default=10, le=100), session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Post).offset(offset).limit(limit))
    posts = result.scalars().all()
    return posts


@router.get("/{post_id}", response_model=PostReadWithAuthor)
async def read_post(post_id: int, session: AsyncSession = Depends(get_session)):
    results = await session.execute(
        select(Post).where(Post.id == post_id).options(selectinload(Post.author)))
    post = results.scalars().first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.patch("/{post_id}", response_model=PostRead)
async def update_post(post_id: int, post_update: PostUpdate, session: AsyncSession = Depends(get_session)):
    db_post = await session.get(Post, post_id)
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")

    update_data = post_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_post, key, value)

    session.add(db_post)
    await session.commit()
    await session.refresh(db_post)
    return db_post


@router.delete("/{post_id}")
async def delete_post(post_id: int, session: AsyncSession = Depends(get_session)):
    post = await session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    await session.delete(post)
    await session.commit()
    return {"ok": True}