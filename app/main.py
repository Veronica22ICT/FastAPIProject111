from fastapi import FastAPI
from app.routers import users
from prometheus_fastapi_instrumentator import Instrumentator, metrics
from prometheus_client import Counter

app = FastAPI(title="User CRUD API")

# Підключаємо роутери
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Welcome to User CRUD API"}

# Створюємо кастомну метрику: Сумарна ціна покупок
TOTAL_REVENUE = Counter("total_revenue_amount", "Total sum of all purchases")

app = FastAPI()

# Реєструємо інструментатор
instrumentator = Instrumentator().instrument(app)

@app.on_event("startup")
async def startup():
    await instrumentator.expose(app)

# Приклад використання кастомної метрики
@app.post("/orders")
async def create_order(price: float):
    # Додаємо ціну до загальної суми
    TOTAL_REVENUE.inc(price)
    return {"status": "Order created", "price": price}