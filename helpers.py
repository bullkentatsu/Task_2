import uuid
import requests

from data import (
    BASE_URL,
    USER_REGISTER,
    USER_LOGIN,
    USER_DATA,
    INGREDIENTS,
    ORDERS
)


def build_user_payload() -> dict:
    unique_email = f"test-{uuid.uuid4().hex}@yandex.ru"
    return {
        "email": unique_email,
        "password": "password",
        "name": "Username"
    }


def register_user(payload: dict) -> requests.Response:
    return requests.post(f"{BASE_URL}{USER_REGISTER}", json=payload)


def login_user(payload: dict) -> requests.Response:
    return requests.post(f"{BASE_URL}{USER_LOGIN}", json=payload)


def update_user(access_token: str | None, payload: dict) -> requests.Response:
    headers = {}
    if access_token:
        headers["Authorization"] = access_token
    return requests.patch(f"{BASE_URL}{USER_DATA}", headers=headers, json=payload)


def delete_user(access_token: str) -> requests.Response:
    return requests.delete(
        f"{BASE_URL}{USER_DATA}",
        headers={"Authorization": access_token}
    )


def get_ingredients() -> requests.Response:
    return requests.get(f"{BASE_URL}{INGREDIENTS}")


def create_order(access_token: str | None, payload: dict) -> requests.Response:
    headers = {}
    if access_token:
        headers["Authorization"] = access_token
    return requests.post(f"{BASE_URL}{ORDERS}", headers=headers, json=payload)


def get_user_orders(access_token: str | None) -> requests.Response:
    headers = {}
    if access_token:
        headers["Authorization"] = access_token
    return requests.get(f"{BASE_URL}{ORDERS}", headers=headers)
