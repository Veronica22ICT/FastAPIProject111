FROM python:3.11-slim

# Встановлюємо poetry
RUN pip install poetry

# Встановлюємо робочу директорію
WORKDIR /app

# Копіюємо файли конфігурації poetry
COPY pyproject.toml poetry.lock* /app/

# Налаштовуємо poetry: не створювати віртуальне середовище всередині контейнера
RUN poetry config virtualenvs.create false && poetry install --no-root

# Копіюємо весь код
COPY . /app

# Команда для запуску з автоперезагрузкою (--reload)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]