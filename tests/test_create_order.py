from data import (
    EMPTY_INGREDIENTS,
    INTERNAL_SERVER_ERROR,
    INVALID_INGREDIENTS,
    NO_INGREDIENTS_RESPONSE,
    UNAUTHORIZED_RESPONSE,
)


class TestCreateOrder:
    def test_create_order_with_authorization_and_ingredients(self, api, registered_user, ingredients):
        response = api.create_order(ingredients, registered_user)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)
        assert {item["_id"] for item in body["order"]["ingredients"]} == set(ingredients)

    def test_create_order_without_authorization(self, api, ingredients):
        response = api.create_order(ingredients)

        assert response.status_code == 401
        assert response.json() == UNAUTHORIZED_RESPONSE

    def test_create_order_without_ingredients(self, api, registered_user):
        response = api.create_order(EMPTY_INGREDIENTS, registered_user)

        assert response.status_code == 400
        assert response.json() == NO_INGREDIENTS_RESPONSE

    def test_create_order_with_invalid_ingredient_hash(self, api, registered_user):
        response = api.create_order(INVALID_INGREDIENTS, registered_user)

        assert response.status_code == 500
        assert INTERNAL_SERVER_ERROR in response.text
