from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.database import create_db_and_tables
from app.routers import posts, users, auth
from app.core.database import create_db_and_tables, async_session_maker
from sqlalchemy import text

@asynccontextmanager
async def lifespan(app: FastAPI):  
    await create_db_and_tables()
    print("Database tables initialized.")
    
    yield
    print("Shutting down...")

app = FastAPI(title="Simple Blog API", lifespan=lifespan)

from fastapi import status

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)

@app.get("/")
def root():
    return {"message": "Blog API is running"}

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    try:
        async with async_session_maker() as session:
            # Attempt a simple 'ping' to the database
            await session.execute(text("SELECT 1"))
            print("Successfully connected to the database!")
    except Exception as e:
        print(f"Database connection failed: {e}") 
        return {"status": "failed", "database": f"Database connection failed: {e}"}
    
    return {"status": "healthy", "database": "connected"}
