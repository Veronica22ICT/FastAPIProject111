from fastapi import APIRouter, Depends, HTTPException, Response, status
from fastapi.security import OAuth2PasswordRequestForm
from app.routers.dependencies import get_current_user
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

# Імпорти твоїх модулів
from app.db.session import get_db
from app.db.models import User
from app.schemas.user import UserCreate, UserResponse
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter(prefix="/users", tags=["users"])


# --- РЕЄСТРАЦІЯ (Лаба 5) ---
@router.post("/register", response_model=UserResponse)
async def register(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    # Перевіряємо, чи такий юзер вже є
    query = select(User).where(User.username == user_data.username)
    result = await db.execute(query)
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Username already registered")

    # Хешуємо пароль ("солимо")
    hashed_pwd = get_password_hash(user_data.password)

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_pwd
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


# --- ЛОГІН (Лаба 5) ---
@router.post("/login")
async def login(
        response: Response,
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: AsyncSession = Depends(get_db)
):
    # Шукаємо юзера
    query = select(User).where(User.username == form_data.username)
    result = await db.execute(query)
    user = result.scalars().first()

    # Перевіряємо пароль
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    # Створюємо токен
    access_token = create_access_token(data={"sub": user.username})

    # Встановлюємо Cookie (HttpOnly)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True,
        samesite="lax"
    )

    return {"message": "Logged in successfully", "token_type": "bearer"}


# --- СТАНДАРТНИЙ CRUD (Переписаний під БД) ---

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    query = select(User).where(User.id == user_id)
    result = await db.execute(query)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    query = select(User).where(User.id == user_id)
    result = await db.execute(query)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    await db.delete(user)
    await db.commit()
    return {"message": "User deleted successfully"}

# Ця ручка тепер доступна ТІЛЬКИ якщо ти залогінився
@router.get("/me", response_model=UserResponse)
async def read_users_me(current_user: User = Depends(get_current_user)):
    # FastAPI сам викличе get_current_user, перевірить токен,
    # знайде юзера і передасть його сюди
    return current_user

# Приклад логічно зрозумілої ручки для Лаби 5:
@router.get("/my-profile-status")
async def get_status(current_user: User = Depends(get_current_user)):
    return {"username": current_user.username, "status": "Active", "is_authenticated": True}