"""读取 .env 中的运行配置，提供默认值，便于 CI 与本地复用。"""
import os
from dotenv import load_dotenv

load_dotenv()

BROWSER = os.getenv("BROWSER", "chrome").lower()
HEADLESS = os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes", "y")
BASE_URL = "https://www.saucedemo.com"
