import uuid

import allure
import pytest

from helpers import update_user


def new_email():
    return f"upd-{uuid.uuid4().hex}@yandex.ru"


@allure.feature("Изменение данных пользователя")
class TestUserUpdate:
    @pytest.mark.parametrize(
        "field,value",
        [
            ("name", "NewName"),
            ("email", new_email()),
        ],
        ids=["update_name", "update_email"],
    )
    @allure.title("Изменение данных пользователя с авторизацией: можно изменить name и email")
    def test_update_user_name_or_email_with_auth_success(self, registered_user, field, value):
        response = update_user(registered_user["access_token"], {field: value})

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"][field] == value

    @allure.title("Изменение данных пользователя с авторизацией: можно изменить password")
    def test_update_user_password_with_auth_success(self, registered_user):
        response = update_user(registered_user["access_token"], {"password": "new-password"})

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True

    @pytest.mark.parametrize(
        "payload",
        [
            {"name": "NoAuthName"},
            {"email": "noauth@email.ru"},
            {"password": "no-auth-password"},
        ],
        ids=["noauth_name", "noauth_email", "noauth_password"],
    )
    @allure.title("Изменение данных пользователя без авторизации: система возвращает ошибку")
    def test_update_user_without_auth_returns_error(self, payload):
        response = update_user(None, payload)

        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "You should be authorised"
