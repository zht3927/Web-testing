"""pytest 夹具：读取配置并构造 API 客户端。"""
import os
import pytest
from dotenv import load_dotenv
from api.endpoints import AuthApi, UsersApi

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "https://dummyjson.com")
TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))


@pytest.fixture
def auth_api():
    return AuthApi(BASE_URL, TIMEOUT)


@pytest.fixture
def users_api():
    return UsersApi(BASE_URL, TIMEOUT)
