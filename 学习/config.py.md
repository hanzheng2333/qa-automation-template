config.py 用于集中管理项目的配置参数（如URL、数据库连接、超时时间等），避免在代码中硬编码，提升可维护性和环境隔离能力。



## 硬编码

会导致：

1. 切换环境需改代码（测试→生产）
2. 敏感信息（密码）暴露在代码中
3. 重复配置（多个文件写相同URL）



## 解决方案：config.py

单环境配置（小项目）：

```python 
# config.py
class Config:
  	# 基础URL
    BASE_URL = "https://staging.example.com"
    
    # 测试账号
    USERNAME = "admin"
    PASSWORD = "123456"
    
    # 超时设置
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    
    # 浏览器设置
    HEADLESS = True
    WINDOW_SIZE = "1920,1080"
```



## 效果

| 作用                                | 说明                         | 价值                            |
| ----------------------------------- | ---------------------------- | ------------------------------- |
| 1. 环境隔离                         | 区分测试/预发/生产环境配置   | ✅ 一键切换环境（无需改代码）    |
| 2. 敏感信息管理                     | 集中存储账号、密钥等         | ✅ 安全可控（配合 `.env` 文件）  |
| 3. 参数统一                         | 超时时间、重试次数等全局参数 | ✅ 避免魔法数字（Magic Numbers） |
| 4. 可维护性（所有测试文件共享配置） | 配置修改只需改一处           | ✅ 降低维护成本                  |
| 5. 团队协作                         | 统一配置规范                 | ✅ 减少环境差异导致的 Bug        |



## config.py 实践（代码模板）

多环境支持（大项目）

```Python
# config.py
import os

class BaseConfig:
    """基础配置（所有环境共享）"""
    WINDOW_SIZE = "1920,1080"
    EXPLICIT_WAIT = 15

class TestConfig(BaseConfig):
    """测试环境"""
    BASE_URL = "https://test.example.com"
    TEST_USER = "test_user"
    TEST_PASSWORD = "test_pass"

class StagingConfig(BaseConfig):
    """预发环境"""
    BASE_URL = "https://staging.example.com"
    TEST_USER = "staging_user"
    TEST_PASSWORD = "staging_pass"

class ProdConfig(BaseConfig):
    """生产环境（通常不用于自动化测试）"""
    BASE_URL = "https://example.com"

# 根据环境变量选择配置
env = os.getenv("ENV", "test").lower()
if env == "staging":
    Config = StagingConfig
elif env == "prod":
    Config = ProdConfig
else:
    Config = TestConfig
```

使用方式：

```bash
ENV=staging pytest  # 运行预发环境测试
pytest               # 默认运行测试环境
```



安全版：敏感信息从.env 加载

```Python
# .env（加入 .gitignore，不提交到代码库）
TEST_USER=admin
TEST_PASSWORD=super_secret_123
DATABASE_URL=postgresql://user:pass@localhost/testdb
```

```python
# config.py
from dotenv import load_dotenv
import os

load_dotenv()  # 加载 .env 文件

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://test.example.com")
    TEST_USER = os.getenv("TEST_USER")
    TEST_PASSWORD = os.getenv("TEST_PASSWORD")
    DATABASE_URL = os.getenv("DATABASE_URL")
```

优势：
- 敏感信息不进入代码仓库
- 开发真本地用.env，CI/CD 用环境变量






最佳实践清单：
1. 避免 把业务逻辑写进config.py

   正确：config.py 只存配置参数，不包含任何函数逻辑。

2. 避免 敏感信息直接写在config.py（危险！会提交到Git）

   正确：

   - 用`.env 文件 + python-dotenv`
   - CI/CD 中用环境变量（非文件）

3. 命令规范

   - 配置项用 大写常量（BASE_URL）
   - 类名用Config后缀（TestConfig, StagingConfig）

4. 环境隔离

   - 通过ENV 环境变量切换配置
   - CI/CD 中显示指定环境

5. 文档化

   - 在config.py 注释说明每个参数用途
   - 提供 .env.example 模板文件

6. 避免过度设计

   - 小项目用单 Config类
   - 大项目再拆分多环境类。




## 与conftest.py的区别

| 文件          | 作用             | 生命周期                              | 典型内容                             |
| ------------- | ---------------- | ------------------------------------- | ------------------------------------ |
| `config.py`   | 存储静态配置参数 | 整个程序运行期间不变                  | URL、账号、超时时间、开关标志        |
| `conftest.py` | 管理动态测试资源 | 按作用域（function/session）创建/销毁 | WebDriver 实例、数据库连接、临时文件 |

类比：

- config.py = 汽车的说明书（油箱容量、轮胎气压）
- conftest.py = 汽车本身（启动/驾驶/熄火）



协同工作示例：

```Python
# config.py
class Config:
    BASE_URL = "https://test.example.com"
    HEADLESS = True

# conftest.py
import pytest
from selenium import webdriver
from config import Config

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    if Config.HEADLESS:
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.get(Config.BASE_URL)  # 使用 config.py 的配置
    yield driver
    driver.quit()
```







