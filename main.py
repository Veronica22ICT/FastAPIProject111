from fastapi import FastAPI

# Створюємо екземпляр додатка
app = FastAPI(title="Lab 1 Template")

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "FastAPI template is running using Poetry",
        "version": "0.1.0"
    }

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "message": "Example of dynamic route"}