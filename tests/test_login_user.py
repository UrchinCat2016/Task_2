import pytest

from data import INCORRECT_CREDENTIALS_RESPONSE, LOGIN_FIELDS
from helpers import make_user


class TestLoginUser:
    def test_login_existing_user(self, api, registered_user):
        response = api.login(registered_user)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"] == {"email": registered_user.email, "name": registered_user.name}
        assert body["accessToken"].startswith("Bearer ")

    @pytest.mark.parametrize("field_name", LOGIN_FIELDS)
    def test_login_with_incorrect_credentials(self, api, registered_user, field_name):
        setattr(registered_user, field_name, getattr(make_user(), field_name))
        response = api.login(registered_user)

        assert response.status_code == 401
        assert response.json() == INCORRECT_CREDENTIALS_RESPONSE
