from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
import bcrypt
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_session
from app.models import User
from app.schemas import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])

def get_password_hash(password: str) -> str:
    pwd_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_pwd = bcrypt.hashpw(pwd_bytes, salt)
    return hashed_pwd.decode('utf-8')

@router.post("/", response_model=UserRead)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_session)):
    print(user)
    result = await session.execute(select(User).where((User.username == user.username) | (User.email == user.email)))
    existing = result.scalars().first()
    if existing:
        raise HTTPException(status_code=400, detail="Username or Email already taken")
    print(f"DEBUG: Password length is {len(user.password)}")
    print(f"DEBUG: Password content is '{user.password}'")
    db_user = User.model_validate(
        user, 
        update={"hashed_password": get_password_hash(user.password)}
    )
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user

@router.get("/{user_id}", response_model=UserRead)
async def read_user(user_id: int, session: AsyncSession = Depends(get_session)):
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user