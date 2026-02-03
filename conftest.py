import pytest

from helpers import (
    build_user_payload,
    register_user,
    delete_user,
    get_ingredients
)


@pytest.fixture
def user_data():
    return build_user_payload()


@pytest.fixture
def registered_user(user_data):
    response = register_user(user_data)
    body = response.json()

    assert response.status_code == 200
    assert body.get("success") is True

    access_token = body["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "access_token": access_token
    }

    delete_user(access_token)


@pytest.fixture
def ingredients_ids():
    response = get_ingredients()
    body = response.json()

    return [body["data"][0]["_id"], body["data"][1]["_id"]]
