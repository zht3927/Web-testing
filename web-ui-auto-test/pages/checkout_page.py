"""Checkout page POM — saucedemo.com 结算两步 + 完成页。"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import allure


class CheckoutPage(BasePage):
    # Step One: 填写收货信息
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    # Step Two: 订单概览
    OVERVIEW_ITEMS = (By.CLASS_NAME, "cart_item")
    OVERVIEW_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    OVERVIEW_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    OVERVIEW_TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BTN = (By.ID, "finish")
    # Complete
    SUCCESS_MSG = (By.CLASS_NAME, "complete-header")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("打开结算页")
    def open(self):
        super().open("/checkout-step-one.html")

    @allure.step("填写收货信息: {first} {last} {zip_code}")
    def fill_info(self, first: str, last: str, zip_code: str):
        self.type_text(*self.FIRST_NAME, first)
        self.type_text(*self.LAST_NAME, last)
        self.type_text(*self.POSTAL_CODE, zip_code)

    @allure.step("点击继续")
    def continue_checkout(self):
        self.click(*self.CONTINUE_BTN)

    @allure.step("完成下单")
    def finish_checkout(self):
        self.click(*self.FINISH_BTN)

    @allure.step("读取下单成功提示")
    def get_success_message(self) -> str:
        return self.get_text(*self.SUCCESS_MSG)

    def is_error_shown(self) -> bool:
        return self.is_visible(*self.ERROR_MSG)

    @allure.step("读取订单概览商品名称")
    def get_overview_item_names(self) -> list:
        return [el.text for el in self.driver.find_elements(*self.OVERVIEW_ITEM_NAMES)]

    def get_overview_subtotal(self) -> float:
        txt = self.get_text(*self.OVERVIEW_SUBTOTAL)  # e.g. "Item total: $29.99"
        return float(txt.split("$")[-1])

    def get_overview_total(self) -> float:
        txt = self.get_text(*self.OVERVIEW_TOTAL)  # e.g. "Total: $32.39"
        return float(txt.split("$")[-1])
