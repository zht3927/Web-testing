"""根据配置创建 WebDriver。

优先使用 Selenium 4.6+ 内置的 Selenium Manager 自动匹配并下载浏览器驱动，
无需手动放置 chromedriver；若环境无法访问网络，可回退到 webdriver-manager。
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from utils.config import BROWSER, HEADLESS


def create_driver(browser: str = BROWSER, headless: bool = HEADLESS):
    browser = (browser or "chrome").lower()

    if browser == "chrome":
        opts = ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--window-size=1920,1080")
        return webdriver.Chrome(options=opts)

    if browser == "edge":
        opts = EdgeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        return webdriver.Edge(options=opts)

    if browser == "firefox":
        opts = FirefoxOptions()
        if headless:
            opts.add_argument("--headless")
        return webdriver.Firefox(options=opts)

    raise ValueError(f"不支持的浏览器: {browser}")
