from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

from app.config import settings

# Engine (połączenie z bazą)
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # pokazuje SQL w konsoli
)

# Sesje
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)

# Base dla modeli
Base = declarative_base()