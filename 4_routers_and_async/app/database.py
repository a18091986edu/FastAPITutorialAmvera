from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import DeclarativeBase, declared_attr, mapped_column, Mapped
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
from app.config import config
from typing import Annotated

database_url = config.main_db.url
print(database_url)

engine = create_async_engine(database_url)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

int_pk = Annotated[int, mapped_column(primary_key=True)]
created_at = Annotated[datetime, mapped_column(server_default=func.now())]
updated_at = Annotated[
    datetime, mapped_column(server_default=func.now(), onupdate=func.now())
]
str_uniq = Annotated[str, mapped_column(unique=True)]
str_nullable = Annotated[str, mapped_column(nullable=True)]


class Base(DeclarativeBase):
    __abstract__ = True

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"

    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]


print("Base.metadata содержит таблицы:")
for table in Base.metadata.tables:
    print(f"  {table}")
