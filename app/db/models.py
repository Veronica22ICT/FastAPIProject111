from sqlalchemy import Column, Integer, String, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from app.db.base import Base

# 1. Модель Користувача
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    # ЦЕ ПОЛЕ ОБОВ'ЯЗКОВЕ ДЛЯ ЛАБИ 5
    hashed_password = Column(String, nullable=False)

    # One-to-One: один юзер - один профіль
    profile = relationship("Profile", back_populates="user", uselist=False)

# 2. Модель Профілю (Зв'язок One-to-One)
class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    user = relationship("User", back_populates="profile")

# 3. Модель Категорії
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)

    # One-to-Many: одна категорія - багато товарів
    products = relationship("Product", back_populates="category")

# 4. Модель Товару (Зв'язок One-to-Many до Категорії)
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    price = Column(Float)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Category", back_populates="products")
    orders = relationship("Order", back_populates="product")

# 5. Модель Замовлення
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    quantity = Column(Integer)
    product_id = Column(Integer, ForeignKey("products.id"))

    product = relationship("Product", back_populates="orders")