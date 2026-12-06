import pytest

from data import REGISTRATION_FIELDS, REQUIRED_FIELDS_RESPONSE, USER_EXISTS_RESPONSE
from helpers import make_user


class TestCreateUser:
    def test_create_unique_user(self, api):
        user = make_user()
        response = api.register(user)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"] == {"email": user.email, "name": user.name}
        assert body["accessToken"].startswith("Bearer ")

    def test_create_existing_user(self, api, registered_user):
        response = api.register(registered_user)

        assert response.status_code == 403
        assert response.json() == USER_EXISTS_RESPONSE

    @pytest.mark.parametrize("field_name", REGISTRATION_FIELDS)
    def test_create_user_without_required_field(self, api, field_name):
        response = api.register(make_user(), omitted_field=field_name)

        assert response.status_code == 403
        assert response.json() == REQUIRED_FIELDS_RESPONSE
