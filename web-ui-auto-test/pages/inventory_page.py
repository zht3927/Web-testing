"""Inventory (products) page POM — saucedemo.com 商品列表 / 筛选排序 / 加购。"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage
import allure


class InventoryPage(BasePage):
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    RESET_LINK = (By.ID, "reset_sidebar_link")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    @allure.step("打开商品列表页")
    def open(self):
        super().open("/inventory.html")

    @allure.step("读取全部商品名称")
    def get_item_names(self) -> list:
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAMES)]

    @allure.step("读取全部商品价格")
    def get_item_prices(self) -> list:
        return [
            float(el.text.replace("$", ""))
            for el in self.driver.find_elements(*self.ITEM_PRICES)
        ]

    def is_item_present(self, item_name: str) -> bool:
        return item_name in self.get_item_names()

    @allure.step("将商品加入购物车: {item_name}")
    def add_item_to_cart(self, item_name: str):
        items = self.driver.find_elements(*self.INVENTORY_ITEMS)
        for item in items:
            name_el = item.find_element(By.CLASS_NAME, "inventory_item_name")
            if name_el.text == item_name:
                btn = item.find_element(
                    By.XPATH, ".//button[contains(@class,'btn_inventory')]"
                )
                btn.click()
                return
        raise ValueError(f"商品 '{item_name}' 不在商品列表中")

    @allure.step("读取购物车角标数量")
    def get_cart_count(self) -> int:
        if not self.is_visible(*self.CART_BADGE):
            return 0
        return int(self.get_text(*self.CART_BADGE))

    @allure.step("按条件排序: {option}")
    def sort_by(self, option: str):
        """option: 'az' | 'za' | 'lohi' | 'hilo'"""
        Select(self.find(*self.SORT_DROPDOWN)).select_by_value(option)

    @allure.step("进入购物车")
    def go_to_cart(self):
        self.click(*self.CART_ICON)

    @allure.step("重置应用状态")
    def reset_app_state(self):
        import time
        self.click(*self.BURGER_MENU)
        time.sleep(0.4)
        self.click(*self.RESET_LINK)

    @allure.step("退出登录")
    def logout(self):
        import time
        self.click(*self.BURGER_MENU)
        time.sleep(0.4)
        logout_el = self.find(*self.LOGOUT_LINK)
        self.driver.execute_script("arguments[0].click();", logout_el)
