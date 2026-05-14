from fastapi import Request, HTTPException, Depends
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.db.models import User
from app.core.security import SECRET_KEY, ALGORITHM


async def get_current_user(request: Request, db: AsyncSession = Depends(get_db)):
    # 1. Дістаємо токен з куки
    token_cookie = request.cookies.get("access_token")
    if not token_cookie:
        raise HTTPException(status_code=401, detail="Not authenticated")

    # 2. Очищаємо префікс "Bearer ", якщо він є
    token = token_cookie.replace("Bearer ", "")

    try:
        # 3. Декодуємо токен
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

    # 4. Шукаємо користувача в базі даних
    query = select(User).where(User.username == username)
    result = await db.execute(query)
    user = result.scalars().first()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found")

    return user