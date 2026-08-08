"""Cart page POM — saucedemo.com 购物车页。"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_BUTTON = (By.ID, "continue-shopping")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='remove']")

    @allure.step("打开购物车页")
    def open(self):
        super().open("/cart.html")

    @allure.step("读取购物车商品名称")
    def get_cart_item_names(self) -> list:
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAMES)]

    @allure.step("读取购物车商品数量")
    def get_cart_item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    @allure.step("进入结算")
    def go_to_checkout(self):
        self.click(*self.CHECKOUT_BUTTON)

    @allure.step("继续购物")
    def continue_shopping(self):
        self.click(*self.CONTINUE_BUTTON)
