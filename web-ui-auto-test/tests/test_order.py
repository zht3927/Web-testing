"""加购、购物车、结算全流程用例（对应简历中的"下单"环节），含金额校验。"""
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from data.users import VALID_USER, ORDER_ITEMS, CHECKOUT_INFO, PRODUCT_PRICES


@pytest.mark.order
class TestOrder:
    def _login(self, login_page, inventory_page):
        login_page.open()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        inventory_page.open()

    @pytest.mark.smoke
    def test_add_to_cart_updates_badge(self, login_page, inventory_page):
        """加购后购物车角标数量正确。"""
        self._login(login_page, inventory_page)
        for name in ORDER_ITEMS:
            inventory_page.add_item_to_cart(name)
        assert inventory_page.get_cart_count() == len(ORDER_ITEMS)

    @pytest.mark.smoke
    def test_checkout_full_flow(self, login_page, inventory_page, cart_page, checkout_page):
        """完整下单：加购 → 购物车 → 结算 → 填信息 → 完成，校验成功提示与金额。"""
        self._login(login_page, inventory_page)

        # 加购
        for name in ORDER_ITEMS:
            inventory_page.add_item_to_cart(name)
        inventory_page.go_to_cart()

        # 购物车校验
        assert cart_page.get_cart_item_count() == len(ORDER_ITEMS)

        # 结算
        cart_page.go_to_checkout()
        checkout_page.fill_info(CHECKOUT_INFO["first"], CHECKOUT_INFO["last"], CHECKOUT_INFO["zip_code"])
        checkout_page.continue_checkout()

        # 订单概览金额校验：小计应等于各项单价之和
        expected_subtotal = round(sum(PRODUCT_PRICES[n] for n in ORDER_ITEMS), 2)
        assert checkout_page.get_overview_subtotal() == expected_subtotal

        # 完成下单
        checkout_page.finish_checkout()
        assert "thank you" in checkout_page.get_success_message().lower()
