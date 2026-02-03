import allure
import requests

from data import BASE_URL, USER_REGISTER
from helpers import delete_user


@allure.feature("Создание пользователя")
class TestUserCreate:
    @allure.title("Создать уникального пользователя")
    def test_create_unique_user_success(self, user_data):
        response = requests.post(f"{BASE_URL}{USER_REGISTER}", json=user_data)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"] == user_data["email"]
        assert body["user"]["name"] == user_data["name"]

        delete_user(body["accessToken"])

    @allure.title("Создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"]
        }

        response = requests.post(f"{BASE_URL}{USER_REGISTER}", json=payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Создать пользователя и не заполнить обязательное поле")
    def test_create_user_without_required_field_returns_error(self, user_data):
        payload = dict(user_data)
        payload.pop("name")

        response = requests.post(f"{BASE_URL}{USER_REGISTER}", json=payload)

        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"
