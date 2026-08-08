"""资源封装：按业务把接口组织成方法，测试代码只调用语义化方法。

目标站：dummyjson.com（公开演示 API，无需注册 / 无需 key）。
- 登录：POST /auth/login  -> 200 {accessToken} / 400
- 用户：GET /users?limit= / GET /users/{id} / POST /users/add(201) / PUT /users/{id} / DELETE /users/{id}
"""
from .base_api import BaseApi


class AuthApi(BaseApi):
    def login(self, username: str, password: str):
        return self.post("auth/login", json={"username": username, "password": password})


class UsersApi(BaseApi):
    def list_users(self, limit: int = 1):
        return self.get("users", params={"limit": limit})

    def get_user(self, user_id: int):
        return self.get(f"users/{user_id}")

    def create_user(self, first_name: str, last_name: str):
        return self.post("users/add", json={"firstName": first_name, "lastName": last_name})

    def update_user(self, user_id: int, first_name: str, last_name: str):
        return self.put(f"users/{user_id}", json={"firstName": first_name, "lastName": last_name})

    def delete_user(self, user_id: int):
        return self.delete(f"users/{user_id}")
