# Web 自动化测试框架合集

面向 **测试开发 / 软件测试** 岗位的自动化测试作品集，包含两套独立可运行的框架：

| 框架 | 技术栈 | 目标 | 实测 |
|---|---|---|---|
| [Web UI 自动化](web-ui-auto-test/) | Selenium 4 + pytest + Allure（Page Object） | 自动操作浏览器跑通电商「登录→商品→购物车→结算」全流程 | 14 条用例，100% 通过 |
| [接口自动化](api-auto-test/) | requests + pytest + Postman/Newman + Allure | 直接打后台 API，校验状态码 / 响应结构 / 关键字段 / CRUD | 11 条用例，100% 通过 |

## 仓库结构

```
Web-testing/
├── web-ui-auto-test/     # Web UI 自动化（Selenium + pytest + Allure）
├── api-auto-test/        # 接口自动化（requests + pytest + Postman）
└── README.md             # 本文件
```

## 快速验证

两个框架均通过 `pytest` 运行，详情见各子项目 README：

```bash
# 接口自动化（无需浏览器，联网即跑）
cd api-auto-test && pip install -r requirements.txt && pytest

# Web UI 自动化（需 Chrome/Edge）
cd web-ui-auto-test && pip install -r requirements.txt && pytest
```

## 技术亮点（简历可用）

- **工程分层**：Page Object / 资源封装，UI 或接口变更只改一处。
- **数据驱动**：`@pytest.mark.parametrize` 覆盖多组登录异常、排序维度、分页。
- **可视化报告**：Allure 步骤 + 失败自动截图；接口侧附 Postman 集合供 Newman 回归。
- **持续集成**：两套均含 GitHub Actions，push / PR 自动回归。
- **实证数据**：UI 14 条、接口 11 条，合计 **25 条用例 100% 通过**。
