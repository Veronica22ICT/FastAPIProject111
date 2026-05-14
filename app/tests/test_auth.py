import pytest


@pytest.mark.asyncio
async def test_register_and_login(client):
    # Тест реєстрації
    reg_data = {"username": "tester", "email": "test@mail.com", "password": "securepassword"}
    response = await client.post("/users/register", json=reg_data)

    assert response.status_code == 200
    assert response.json()["username"] == "tester"

    # Тест логіна (перевірка кукі)
    login_data = {"username": "tester", "password": "securepassword"}
    login_res = await client.post("/users/login", data=login_data)  # OAuth2 використовує data

    assert login_res.status_code == 200
    assert "access_token" in login_res.cookies