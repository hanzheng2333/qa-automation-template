import pytest
from api.user_client import UserClient

class TestUserAPI:

    @pytest.mark.smoke
    def test_get_user_success(self, config):
        client = UserClient(config.get_base_url())
        resp = client.get_user(1)
        assert resp.status_code == 200
        assert "id" in resp.json()

    @pytest.mark.regression
    def test_get_nonexistent_user(self, config):
        client = UserClient(config.get_base_url())
        resp = client.get_user(9999)
        assert resp.status_code == 404