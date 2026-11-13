from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings

class Base(DeclarativeBase):
    pass

engine = create_async_engine(settings.db_url, echo=True)
Session = async_sessionmaker(engine)

