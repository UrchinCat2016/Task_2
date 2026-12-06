import pytest

from data import PROFILE_FIELDS, UNAUTHORIZED_RESPONSE, UPDATE_FIELDS
from helpers import make_user


class TestUpdateUser:
    @pytest.mark.parametrize("field_name", PROFILE_FIELDS)
    def test_update_user_with_authorization(self, api, registered_user, field_name):
        setattr(registered_user, field_name, getattr(make_user(), field_name))
        response = api.update_user(registered_user, field_name)
        saved = api.get_user(registered_user)
        expected = {"email": registered_user.email, "name": registered_user.name}

        assert response.status_code == 200
        assert response.json() == {"success": True, "user": expected}
        assert saved.status_code == 200
        assert saved.json() == {"success": True, "user": expected}

    def test_update_password_with_authorization(self, api, registered_user):
        registered_user.password = make_user().password
        response = api.update_user(registered_user, "password")
        login = api.login(registered_user)
        expected = {"email": registered_user.email, "name": registered_user.name}

        assert response.status_code == 200
        assert response.json() == {"success": True, "user": expected}
        assert login.status_code == 200
        assert login.json()["success"] is True

    @pytest.mark.parametrize("field_name", UPDATE_FIELDS)
    def test_update_user_without_authorization(self, api, registered_user, field_name):
        setattr(registered_user, field_name, getattr(make_user(), field_name))
        response = api.update_user(registered_user, field_name, authenticated=False)

        assert response.status_code == 401
        assert response.json() == UNAUTHORIZED_RESPONSE
