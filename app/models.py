import datetime

from sqlalchemy import Integer, String, Boolean, DateTime, func
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped

import config

from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncAttrs

engine = create_async_engine(config.PG_DSN)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase, AsyncAttrs):
    @property
    def id_dict(self) -> dict:
        return {"id": self.id}

class Todo(Base):
    __tablename__ = 'todo'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, index=True)
    important: Mapped[bool] = mapped_column(Boolean, default=False)
    done: Mapped[bool] = mapped_column(Boolean, default=False)
    start_time: Mapped[datetime.datetime] = mapped_column(DateTime, server_default=func.now())
    end_time: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=True)

    @property
    def dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'important': self.important,
            'done': self.done,
            'start_time': self.start_time.isoformat(),
            'end_time': (self.end_time.isoformat() if self.end_time is not None else None),
        }

ORM_OBJ = Todo
ORM_CLS = type[Todo]

async def init_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

async def close_orm():
    await engine.dispose()