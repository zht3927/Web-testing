"""接口测试数据（集中管理，便于数据驱动与扩展）。"""

# 合法登录凭据（dummyjson.com 官方示例账号）
VALID_LOGIN = {"username": "emilys", "password": "emilyspass"}

# 登录用例：(用户名, 密码, 期望状态码)
LOGIN_CASES = [
    ("emilys", "emilyspass", 200),
    ("emilys", "wrong", 400),
    ("", "", 400),
]

# 用户列表 limit 用例
USER_LIMITS = [1, 3]

# 查询单条用户时，响应需包含的关键字段
USER_REQUIRED_KEYS = {"id", "firstName", "lastName", "email"}
EXISTING_USER_ID = 1

# 增删改用例（键名与客户端方法参数对齐：first_name / last_name）
CREATE_PAYLOAD = {"first_name": "Zhao Hongtao", "last_name": "QA"}
UPDATE_PAYLOAD = {"first_name": "Zhao HT", "last_name": "SDET"}
