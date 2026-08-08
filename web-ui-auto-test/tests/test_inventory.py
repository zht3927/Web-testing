"""商品浏览与筛选用例（对应简历中的"搜索"环节）。

说明：saucedemo.com 没有搜索框，因此用"商品列表 + 排序筛选 + 指定商品检索"
来覆盖搜索/筛选核心诉求；框架与页面对象已解耦，换成带搜索框的站点只需补一个
search() 方法即可，无需改动测试逻辑。
"""
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from data.users import VALID_USER, PRODUCTS


@pytest.mark.search
class TestInventory:
    def _login(self, login_page, inventory_page):
        login_page.open()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        inventory_page.open()

    def test_product_list_loaded(self, login_page, inventory_page):
        """商品列表应加载且数量大于 0。"""
        self._login(login_page, inventory_page)
        assert len(inventory_page.get_item_names()) > 0

    def test_search_product_present(self, login_page, inventory_page):
        """能检索到指定商品（按名称校验存在）。"""
        self._login(login_page, inventory_page)
        for name in PRODUCTS.values():
            assert inventory_page.is_item_present(name), f"未找到商品: {name}"

    @pytest.mark.parametrize("option,expected_first", [
        ("az", "Sauce Labs Backpack"),
        ("za", "Test.allTheThings() T-Shirt (Red)"),
        ("lohi", "Sauce Labs Onesie"),
        ("hilo", "Sauce Labs Fleece Jacket"),
    ])
    def test_sort_order(self, login_page, inventory_page, option, expected_first):
        """按不同维度排序后，首项应符合预期。"""
        self._login(login_page, inventory_page)
        inventory_page.sort_by(option)
        assert inventory_page.get_item_names()[0] == expected_first

    def test_price_low_to_high_sorted(self, login_page, inventory_page):
        """价格升序排序后，价格序列应非递减。"""
        self._login(login_page, inventory_page)
        inventory_page.sort_by("lohi")
        prices = inventory_page.get_item_prices()
        assert prices == sorted(prices)
