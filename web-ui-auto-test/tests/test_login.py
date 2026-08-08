"""登录流程用例：合法登录 + 多组异常登录（数据驱动）。"""
import pytest
from pages.login_page import LoginPage
from data.users import VALID_USER, LOGIN_NEGATIVE_CASES


@pytest.mark.login
class TestLogin:
    @pytest.mark.smoke
    def test_valid_login_redirects_to_inventory(self, login_page):
        """标准用户能登录并跳转到商品列表页。"""
        login_page.open()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        assert "inventory" in login_page.current_url

    @pytest.mark.parametrize("username,password,keyword", LOGIN_NEGATIVE_CASES)
    def test_negative_login_shows_error(self, login_page, username, password, keyword):
        """非法账号 / 锁账号 / 空字段登录应给出错误提示。"""
        login_page.open()
        login_page.login(username, password)
        assert login_page.is_error_displayed()
        assert keyword in login_page.get_error_message().lower()
