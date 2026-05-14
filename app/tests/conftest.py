import pytest
import asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.session import get_db
from app.db.base import Base

# 1. Посилання на ТЕСТОВУ базу
TEST_DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/fastapi_test_db"

engine_test = create_async_engine(TEST_DATABASE_URL, echo=True)
AsyncSessionTesting = sessionmaker(engine_test, class_=AsyncSession, expire_on_commit=False)

# 2. Створюємо таблиці перед тестами, видаляємо після
@pytest.fixture(scope="session", autouse=True)
async def prepare_database():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# 3. Функція-замінник для get_db
async def override_get_db():
    async with AsyncSessionTesting() as session:
        yield session

# 4. САМА ПІДМІНА (Override)
app.dependency_overrides[get_db] = override_get_db

# 5. Клієнт для імітації запитів
@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac