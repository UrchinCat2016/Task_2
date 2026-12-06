from data import UNAUTHORIZED_RESPONSE


class TestGetOrders:
    def test_get_orders_with_authorization(self, api, registered_user, user_order):
        response = api.get_orders(registered_user)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert [order["number"] for order in body["orders"]] == [user_order]

    def test_get_orders_without_authorization(self, api):
        response = api.get_orders()

        assert response.status_code == 401
        assert response.json() == UNAUTHORIZED_RESPONSE
