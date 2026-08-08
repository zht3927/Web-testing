# 接口自动化测试框架（requests + pytest）

> 与同仓库的 Web UI 自动化框架（Selenium + pytest）配套，构成"UI + 接口"双框架测试作品集。
> 目标站为公开演示 API [dummyjson.com](https://dummyjson.com)，**无需注册、无需 key**，本地 / CI 均可实测。

## 功能特性
- **技术栈**：Python + `requests` + `pytest`，资源封装 + 数据驱动。
- **覆盖维度**：状态码断言、响应结构校验、关键字段断言、分页(limit)、CRUD。
- **数据驱动**：`@pytest.mark.parametrize` 覆盖多组登录 / 分页用例。
- **报告**：`allure-pytest` 可视化步骤与结果。
- **接口调试**：附 Postman 集合 + Newman 命令行回归。
- **CI**：GitHub Actions 每次 push / PR 自动回归。

## 工程结构
```
api-auto-test/
├── api/                  # 接口客户端层
│   ├── base_api.py       # 请求封装（get/post/put/delete，统一超时）
│   └── endpoints.py      # AuthApi / UsersApi 资源封装
├── tests/                # 测试用例（按业务分文件）
│   ├── test_auth.py      # 登录：合法拿 token + 多组状态码
│   ├── test_users.py     # 用户查询：结构 / 关键字段 / 分页
│   └── test_crud.py      # 用户增删改
├── data/test_data.py     # 测试数据集中管理
├── postman/              # Postman 集合（Newman 回归用）
├── conftest.py           # 夹具：构造 API 客户端
├── pytest.ini           # pytest 配置 + markers
├── requirements.txt
└── .github/workflows/ci.yml
```

## 快速开始
```bash
# 1. 创建并激活虚拟环境
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3.（可选）配置环境变量
cp .env.example .env

# 4. 运行全部用例
pytest

# 5. 按标记运行
pytest -m smoke
pytest -m "auth or users or crud"
```

## Allure 报告
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Postman + Newman 回归
```bash
npm install -g newman
newman run postman/reqres-api-collection.json
```

## 测试用例概览
| 模块 | 用例 | 断言重点 | 目标接口 |
|---|---|---|---|
| 登录 | 合法 + 3 组异常 | 200 / accessToken；400 状态码 | POST /auth/login |
| 用户查询 | 列表结构、单条、分页 | users 数组、关键字段、id 一致、limit 生效 | GET /users, /users/{id} |
| 增删改 | 创建 / 更新 / 删除 | 201/200、回声字段 | POST /users/add, PUT /users/{id}, DELETE /users/{id} |

> 实测：**11 条接口用例，100% 通过**（网络可达 dummyjson.com 时本地 / CI 可真跑）。
