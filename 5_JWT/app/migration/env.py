import asyncio
import sys
from os.path import dirname, abspath
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# Добавляем путь к проекту
sys.path.insert(0, dirname(dirname(abspath(__file__))))

# ИМПОРТЫ ДОЛЖНЫ БЫТЬ ЗДЕСЬ, ПОСЛЕ sys.path
from app.database import Base, database_url as DATABASE_URL
from app.students.models import Student
from app.majors.models import Major 
from app.users.models import User

# Получаем конфигурацию Alembic
config = context.config
config.set_main_option("sqlalchemy.url", DATABASE_URL)

# Интерпретируем config файл для логирования
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

print("Таблицы в Base.metadata:", list(Base.metadata.tables.keys()))

# Метаданные для автогенерации - ВАЖНО!
target_metadata = Base.metadata

# Проверка: видит ли Alembic таблицы
print("Alembic видит следующие таблицы:")
for table_name in Base.metadata.tables.keys():
    print(f"  - {table_name}")


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """In this scenario we need to create an Engine
    and associate a connection with the context.

    """

    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""

    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
