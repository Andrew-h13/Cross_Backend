from contextlib import asynccontextmanager
from typing import AsyncIterator
from fastapi import FastAPI, Depends
from sqlalchemy.exc import SQLAlchemyError
from app.database import engine
from app.auth import oauth2_scheme, decoded_access_token
from app.routers import auth, users, protected

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    try:
        async with engine.begin() as conn:
            await conn.execute("SELECT 1")
        print("Connected to the database successfully.")
        yield
    except SQLAlchemyError as e:
        print("Failed to connect to the database:", str(e))
        yield

app = FastAPI(lifespan=lifespan)

# include routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(protected.router, prefix="/protected", tags=["Protected"])


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI + PostgreSQL!"}

