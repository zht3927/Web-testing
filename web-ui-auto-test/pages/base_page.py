"""Base page — 所有页面对象的公共基类，封装通用等待与元素操作。

设计要点：
- 所有页面对象继承此类，测试代码只调用页面方法，不出现裸选择器；
- 关键操作打上 @allure.step，报告里能看到可读的步骤链路；
- screenshot() 在用例失败时由 conftest 调用，自动把截图塞进 Allure 报告。
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import allure


class BasePage:
    BASE_URL = "https://www.saucedemo.com"
    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    @allure.step("打开页面: {path}")
    def open(self, path=""):
        self.driver.get(self.BASE_URL + path)

    @allure.step("查找元素")
    def find(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    @allure.step("点击元素")
    def click(self, by, value):
        el = self.wait.until(EC.element_to_be_clickable((by, value)))
        el.click()
        return el

    @allure.step("输入文本: {text}")
    def type_text(self, by, value, text):
        el = self.find(by, value)
        el.clear()
        el.send_keys(text)

    @allure.step("读取元素文本")
    def get_text(self, by, value) -> str:
        return self.find(by, value).text.strip()

    def is_visible(self, by, value, timeout=3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, value))
            )
            return True
        except Exception:
            return False

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    def screenshot(self, name="failure"):
        """把当前页面截图附加到 Allure 报告，便于失败定位。"""
        try:
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name=name,
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass
