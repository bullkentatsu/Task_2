import allure

from helpers import create_order


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients_success(self, registered_user, ingredients_ids):
        response = create_order(
            registered_user["access_token"],
            {"ingredients": ingredients_ids}
        )

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации и с ингредиентами")
    def test_create_order_without_auth_and_ingredients_success(self, ingredients_ids):
        response = create_order(None, {"ingredients": ingredients_ids})

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "order" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_error(self, registered_user):
        response = create_order(registered_user["access_token"], {})

        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredients_hash_returns_error(self, registered_user):
        response = create_order(
            registered_user["access_token"],
            {"ingredients": ["invalid_hash"]}
        )

        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert "message" in body
