"""用户查询接口用例：响应结构、关键字段、分页(limit)（数据驱动）。"""
import pytest
from data.test_data import USER_LIMITS, USER_REQUIRED_KEYS, EXISTING_USER_ID


@pytest.mark.users
class TestUsers:
    @pytest.mark.smoke
    def test_list_users_structure(self, users_api):
        """列表接口响应应包含 users 数组、total，且 limit 生效。"""
        resp = users_api.list_users(2)
        assert resp.status_code == 200
        body = resp.json()
        assert "users" in body and isinstance(body["users"], list)
        assert body.get("limit") == 2
        assert len(body["users"]) == 2

    def test_single_user_matches_id(self, users_api):
        """单条查询应返回与请求 id 一致的用户，且含关键字段。"""
        resp = users_api.get_user(EXISTING_USER_ID)
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == EXISTING_USER_ID
        assert USER_REQUIRED_KEYS.issubset(data.keys())

    @pytest.mark.parametrize("limit", USER_LIMITS)
    def test_list_limit_respected(self, users_api, limit):
        """不同 limit 应返回对应数量的数据列表。"""
        resp = users_api.list_users(limit)
        assert resp.status_code == 200
        assert len(resp.json()["users"]) == limit
