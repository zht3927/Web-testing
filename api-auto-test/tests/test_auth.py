"""认证接口用例：合法登录拿 token + 多组状态码断言（数据驱动）。"""
import pytest
from data.test_data import VALID_LOGIN, LOGIN_CASES


@pytest.mark.auth
@pytest.mark.smoke
class TestAuth:
    @pytest.mark.smoke
    def test_valid_login_returns_token(self, auth_api):
        """合法登录应返回 200 且响应含 accessToken。"""
        resp = auth_api.login(VALID_LOGIN["username"], VALID_LOGIN["password"])
        assert resp.status_code == 200
        assert "accessToken" in resp.json()

    @pytest.mark.parametrize("username,password,expected_status", LOGIN_CASES)
    def test_login_status_codes(self, auth_api, username, password, expected_status):
        """非法 / 空字段登录应返回对应状态码。"""
        resp = auth_api.login(username, password)
        assert resp.status_code == expected_status
