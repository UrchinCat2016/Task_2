import pytest

from api import StellarApi
from helpers import make_user


@pytest.fixture
def api():
    client = StellarApi()
    yield client
    client.cleanup()


@pytest.fixture
def registered_user(api):
    user = make_user()
    response = api.register(user)
    response.raise_for_status()
    if not user.access_token:
        raise RuntimeError("Регистрация не вернула токен")
    return user


@pytest.fixture
def ingredients(api):
    response = api.get_ingredients()
    response.raise_for_status()
    items = response.json()["data"]
    bun = next(item["_id"] for item in items if item["type"] == "bun")
    filling = next(item["_id"] for item in items if item["type"] == "main")
    return [bun, filling]


@pytest.fixture
def user_order(api, registered_user, ingredients):
    response = api.create_order(ingredients, registered_user)
    response.raise_for_status()
    return response.json()["order"]["number"]
