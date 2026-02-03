import allure

from helpers import get_user_orders


@allure.feature("Получение заказов пользователя")
class TestGetOrdersList:
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_with_auth_success(self, registered_user):
        response = get_user_orders(registered_user["access_token"])

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "orders" in body
        assert "total" in body
        assert "totalToday" in body

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_orders_without_auth_returns_error(self):
        response = get_user_orders(None)

        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "You should be authorised"
