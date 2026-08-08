"""用户增删改接口用例：覆盖 POST / PUT / DELETE 与状态码、回声字段断言。"""
import pytest
from data.test_data import CREATE_PAYLOAD, UPDATE_PAYLOAD, EXISTING_USER_ID


@pytest.mark.crud
class TestCrud:
    @pytest.mark.smoke
    def test_create_user(self, users_api):
        """创建用户应返回 201，并回声 firstName / lastName 且含 id。"""
        resp = users_api.create_user(**CREATE_PAYLOAD)
        assert resp.status_code == 201
        body = resp.json()
        assert body["firstName"] == CREATE_PAYLOAD["first_name"]
        assert body["lastName"] == CREATE_PAYLOAD["last_name"]
        assert "id" in body

    def test_update_user(self, users_api):
        """更新用户应返回 200，并回声更新后的 firstName / lastName。"""
        resp = users_api.update_user(EXISTING_USER_ID, **UPDATE_PAYLOAD)
        assert resp.status_code == 200
        body = resp.json()
        assert body["firstName"] == UPDATE_PAYLOAD["first_name"]
        assert body["lastName"] == UPDATE_PAYLOAD["last_name"]

    def test_delete_user(self, users_api):
        """删除用户应返回 200（dummyjson 删除成功返回 200）。"""
        resp = users_api.delete_user(EXISTING_USER_ID)
        assert resp.status_code == 200
