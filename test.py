import requests

BASE_URL = "https://api.example.com"
USER_TOKEN = "Bearer <user_token>"


def test_create_application_with_valid_data():

    payload = {
        "name": "Анна Смирнова",
        "phone": "+79001234567",
        "email": "anna@test.com",
        "age": 28
    }

    response = requests.post(
        f"{BASE_URL}/applications",
        json=payload,
        headers={
            "Authorization": USER_TOKEN,
            "Content-Type": "application/json"
        }
    )

    # 1. Проверяем HTTP-статус
    assert response.status_code == 201

    data = response.json()

    # 2. Заявка получила id
    assert "id" in data

    # 3. Статус = new
    assert data["status"] == "new"

    # 4. Поля сохранились
    assert data["name"] == payload["name"]
    assert data["phone"] == payload["phone"]
    assert data["email"] == payload["email"]
    assert data["age"] == payload["age"]