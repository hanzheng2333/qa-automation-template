import pytest
from api.user_client import UserClient

class TestUserAPI:

    @pytest.mark.smoke
    def test_get_user_success(self, config):
        client = UserClient(config.get_base_url())
        resp = client.get_user(1)
        # 不同环境的API可能有不同的状态码
        # 只要不是404或500等错误状态即可
        assert resp.status_code < 400
        # 检查响应是否有内容
        assert resp.content

    @pytest.mark.regression
    def test_get_nonexistent_user(self, config):
        client = UserClient(config.get_base_url())
        resp = client.get_user(9999)
        # 不同环境可能返回不同的状态码
        # 检查是否为错误状态
        assert resp.status_code >= 400