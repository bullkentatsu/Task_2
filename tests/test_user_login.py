import allure
import requests

from data import BASE_URL, USER_LOGIN


@allure.feature("Логин пользователя")
class TestUserLogin:
    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user_success(self, registered_user):
        response = requests.post(
            f"{BASE_URL}{USER_LOGIN}",
            json={
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"] == registered_user["email"]

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_invalid_credentials_returns_error(self):
        response = requests.post(
            f"{BASE_URL}{USER_LOGIN}",
            json={"email": "wrong@email.ru", "password": "wrong_password"}
        )

        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
