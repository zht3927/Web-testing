"""测试数据：账号、商品、下单信息（集中管理，便于数据驱动）。"""

# 合法账号（saucedemo.com 官方固定演示账号）
VALID_USER = {"username": "standard_user", "password": "secret_sauce"}
LOCKED_USER = {"username": "locked_out_user", "password": "secret_sauce"}

# 登录异常用例：(用户名, 密码, 期望错误关键字)
LOGIN_NEGATIVE_CASES = [
    ("locked_out_user", "secret_sauce", "locked out"),
    ("standard_user", "wrong_pass", "epic sadface"),
    ("", "", "epic sadface"),
    ("unknown_user", "secret_sauce", "epic sadface"),
]

# 商品检索/筛选：用于校验"搜索"到的商品存在
PRODUCTS = {
    "backpack": "Sauce Labs Backpack",
    "bike_light": "Sauce Labs Bike Light",
    "bolt_tshirt": "Sauce Labs Bolt T-Shirt",
    "fleece_jacket": "Sauce Labs Fleece Jacket",
    "onesie": "Sauce Labs Onesie",
    "red_tshirt": "Test.allTheThings() T-Shirt (Red)",
}

# 商品单价（用于结算金额断言）
PRODUCT_PRICES = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}

# 下单用例：商品名 + 收货信息
ORDER_ITEMS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
]
CHECKOUT_INFO = {"first": "Zhao", "last": "Hongtao", "zip_code": "116000"}
