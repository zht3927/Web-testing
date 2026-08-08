# Web UI 自动化测试框架（Selenium + pytest + Allure）

一套面向 **测试开发 / 软件测试** 岗位的 Web UI 自动化作品：基于 Python + Selenium 4 + pytest，采用 **Page Object Model（POM）** 分层，覆盖电商站点 **登录 → 商品浏览/筛选 → 加购 → 结算** 核心链路，集成 **Allure** 可视化报告与 **GitHub Actions** CI。

> 目标演示站：[saucedemo.com](https://www.saucedemo.com)（Swag Labs，公开电商演示站，登录/商品/购物车/结算流程齐全，面试官能直接复现）。

## 技术亮点

- **Page Object 分层**：`pages/` 封装页面元素与操作，`tests/` 只写断言，UI 变更只改一处。
- **数据驱动**：`@pytest.mark.parametrize` 覆盖多组登录异常、多种排序维度。
- **Allure 报告**：关键步骤打 `@allure.step`，失败时自动截图并附到报告。
- **失败定位**：`conftest` 钩子在用例失败时自动截图；显式等待替代 `time.sleep` 提升稳定性。
- **工程化**：`.env` 管理账号（不写死源码）、Selenium Manager 自动管理驱动、CI 每次 push 自动回归。
- **可扩展**：换成任意带登录/搜索/下单的站点，只需新增/修改 `pages/` 页面对象。

## 项目结构

```
web-ui-auto-test/
├── pages/                 # Page Object 层（页面元素与操作）
│   ├── base_page.py       #   公共基类：等待 / 点击 / 输入 / 截图
│   ├── login_page.py      #   登录页
│   ├── inventory_page.py  #   商品列表 / 筛选排序 / 加购
│   ├── cart_page.py       #   购物车
│   └── checkout_page.py   #   结算（两步 + 完成）
├── tests/                 # 测试用例层（只做断言）
│   ├── test_login.py      #   登录：合法 + 多组异常
│   ├── test_inventory.py  #   商品浏览/筛选（搜索）
│   └── test_order.py      #   加购→结算全流程 + 金额校验
├── utils/                 # 工具层
│   ├── config.py          #   读取 .env 配置
│   └── driver_factory.py  #   按浏览器/无头创建 driver
├── data/                  # 测试数据（账号/商品/价格）
│   └── users.py
├── conftest.py            # 夹具 + 失败截图钩子
├── pytest.ini             # pytest 配置（markers / allure）
├── requirements.txt
├── .env.example
├── .gitignore
└── .github/workflows/ci.yml   # GitHub Actions 自动回归
```

## 快速开始

```bash
# 1. 创建并激活虚拟环境（用 WorkBuddy 管理的 Python 亦可）
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate    # macOS / Linux

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置账号（复制模板，按需修改；演示站用默认即可）
cp .env.example .env

# 4. 运行全部用例（默认无头 + 生成 Allure 结果）
pytest

# 5. 查看 Allure 报告
allure serve allure-results
```

## 常用运行方式

```bash
pytest -m smoke                 # 只跑冒烟（登录 + 核心下单主链路）
pytest -m login                 # 只跑登录用例
pytest tests/test_order.py -v   # 跑指定文件
pytest -n auto                  # 并行执行（需已装 pytest-xdist）
pytest --env BROWSER=firefox    # 换浏览器（在 .env 改也行）
```

## 用例覆盖

| 模块 | 场景 | 类型 |
|---|---|---|
| 登录 | 标准用户登录跳商品页 | 正向 |
| 登录 | 锁账号 / 错密码 / 空字段 / 未知用户 | 异常（数据驱动） |
| 商品 | 列表加载、指定商品检索、4 种排序维度、价格升序校验 | 筛选/搜索 |
| 下单 | 加购角标数量、购物车数量、结算金额校验、完成提示 | 正向 E2E |

## CI / GitHub Actions

`.github/workflows/ci.yml`：每次 push / PR 在 `ubuntu-latest` 上用无头 Chrome 自动跑 `smoke/login/search/order` 套件，并上传 Allure 结果产物。本地跑通后把仓库推到 GitHub 即自动启用。

## 扩展说明

- **接入真实搜索框站点**：在 `InventoryPage` 增加 `search(keyword)` 方法（定位搜索输入框 + 回车），`test_inventory` 增加对应用例即可，无需改动其他页面。
- **接口自动化**：另起 `api-tests/` 目录用 `requests + pytest` 即可与本框架并存，复用同一套 `pytest.ini` 与 CI。
