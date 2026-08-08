"""API 客户端基类：封装请求方法，统一超时、请求头与 Allure 步骤。"""
import requests
import allure


class BaseApi:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    @allure.step("GET {path}")
    def get(self, path, params=None, **kwargs):
        return self.session.get(self._url(path), params=params, timeout=self.timeout, **kwargs)

    @allure.step("POST {path}")
    def post(self, path, json=None, **kwargs):
        return self.session.post(self._url(path), json=json, timeout=self.timeout, **kwargs)

    @allure.step("PUT {path}")
    def put(self, path, json=None, **kwargs):
        return self.session.put(self._url(path), json=json, timeout=self.timeout, **kwargs)

    @allure.step("DELETE {path}")
    def delete(self, path, **kwargs):
        return self.session.delete(self._url(path), timeout=self.timeout, **kwargs)
