from sqlalchemy import select
from app.db.models import User

@pytest.mark.asyncio
async def test_user_exists_in_db():
    async with AsyncSessionTesting() as session:
        # Перевіряємо, чи користувач 'tester' з попереднього тесту є в базі
        result = await session.execute(select(User).where(User.username == "tester"))
        user = result.scalars().first()
        assert user is not None
        assert user.username == "tester"