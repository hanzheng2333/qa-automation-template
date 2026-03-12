## 测试环境

**创建`.env`文件并安全存储测试账号**



目标：

- 创建`.env`文件 存储 **敏感信息**（如测试账号）。
- 确保`.env`不会被提交到 Git 仓库
- 在代码中安全读取配置



注意：

1. 文件名是 `.env`（以.开头，表示隐藏文件）
2. 必须放在 **项目根目录**（与 pytest.ini、requirements.txt同级）



代码实践 ：

> 涉及：安全存储敏感信息+防止代码泄露+团队协作规范

1. 在项目根目录创建文件

```bash
# 在项目根目录创建文件
touch .env

# 在 VS Code 中打开并编辑.env 文件
code .env
```



2. 编辑.env 文件

   - 每行一个变量（key=value）
   - 不要加引号（除非值包含空格）
   - 注释以#开头

   ```ini
   # .env（ini文件）
   # 测试环境账号
   TEST_USERNAME=admin_test
   TEST_PASSWORD=SecurePass123!
   
   # 数据库连接（可选）
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=test_db
   
   # 其他敏感配置
   API_KEY=sk_test_abc123xyz789
   ```

3. 将 .env 加入`.gitignore`

   ```bash
   # 检查是否存在 .gitignore
   ls -a | grep .gitignore
   
   # 若没有，创建.gitignore
   echo '.env' > .gitignore
   
   # 若有，追加.env
   echo '.env' >> .gitignore
   
   # 验证 .gitignore内容
   cat .gitignore		# 输出中应包含.env
   
   #　验证是否失效
   git status			# 输出中不应该出现.env（如已跟踪，需先取消跟踪）
   ```

4. 如果 `.env` 已被 Git 跟踪（需紧急处理）

   - 若已经 `git add .env` ，需取消跟踪。

     ```bash
     # 从 Git 索引中移除（保留本地文件）
     git rm --cached .env
     
     # 确保 .gitignore 包含 .env
     echo '.env' >> .gitignore
     
     # 提交 .gitignore 更新
     git add .gitignore
     git commit -m "chore:ignore .env file"
     ```

   - 如已推送到远程仓库：

     - 立即在 Git 平台删除该文件
     - 重置密码（因为历史记录中可能有敏感信息）

5. 在 Python 代码中读取 .env

   1. 安装 python-dotenv

   ```bash
   # 安装 python-dotenv
   pip install python-dotenv
   
   # 验证
   pip list | grep dotenv
   ```

   2. 在代码中加载配置

      - 全局加载（推荐）

        `load_dotenv() 、 os.getenv()`

        ```Python
        # config.py
        from dotenv import load_dotenv
        import os
        
        # 加载 .env 文件（只调用一次）
        load_dotenv()
        
        class Config:
            TEST_USERNAME = os.getenv("TEST_USERNAME")
            TEST_PASSWORD = os.getenv("TEST_PASSWORD")
            DB_HOST = os.getenv("DB_HOST", "localhost")  # 默认值
        ```

        

      - 按需加载

        ```Python
        # test_login.py
        import os
        from dotenv import dotenv_values
        
        def test_login():
            config = dotenv_values(".env")  # 返回字典
            username = config["TEST_USERNAME"]
            password = config["TEST_PASSWORD"]
            # ... 测试逻辑
        ```

6. 在测试中使用

   ```Python
   # tests/test_login.py
   import pytest
   from config import Config
   from pages.login_page import LoginPage
   
   def test_valid_login(driver):
       login_page = LoginPage(driver)
       login_page.open()
       login_page.login(Config.TEST_USERNAME, Config.TEST_PASSWORD)
       assert login_page.is_logged_in()
   ```

7. 验证配置是否生效

   1. 创建测试脚本

      ```python 
      # test_env.py
      from dotenv import load_dotenv
      import os
      
      load_dotenv()
      
      print("TEST_USERNAME:", os.getenv("TEST_USERNAME"))
      print("TEST_PASSWORD:", os.getenv("TEST_PASSWORD"))
      ```

      

   2. 运行测试

      ```
      python test_env.py
      ```

   3. 预期输出

      ```text
      TEST_USERNAME: admin_test
      TEST_PASSWORD: SecurePass123!
      ```

   4. 错误情况：输出 `None`

      - 检查`.env`文件路径（必须在当前工作目录）
      - 检查 `load_dotenv()`是否调用
      - 检查 `.env` 文件格式（无多余空格/引号）

8. CI/CD 中的安全实践

   CI 服务器没有 .env 文件怎么办？

   解决方案：用 **环境变量** 替代。

   ```yaml
   # GitHub Actions 示例 (.github/workflows/test.yml)
   name: Tests
   on: [push]
   jobs:
     test:
       runs-on: ubuntu-latest
       env:
         TEST_USERNAME: ${{ secrets.TEST_USERNAME }}  # 从 Secrets 读取
         TEST_PASSWORD: ${{ secrets.TEST_PASSWORD }}
       steps:
         - uses: actions/checkout@v4
         - run: pip install -r requirements.txt
         - run: pytest  # 代码会自动读取环境变量
   ```


   优势：

   - 本地开发用 `.env`

   - CI/CD 用环境变量

   - 同一套代码，无缝切换

     

安全警告：

1. 永远不要提交`.env`到 Git

   即使是私有仓库也可能泄露

2. 定期轮换测试账号密码

   自动化测试账号应有独立权限（非生产账号）

3. 最小权限原则

   测试账号只能访问测试数据

4. CI 中使用 Secrets

   → GitHub Secrets / GitLab CI Variables / Jenkins Credentials

5. 本地开发完成后清理

   → 删除本地 `.env` 中的生产密钥



## 多环境切换

用`ENV=staging pytest` 验证环境切换

目标：通过命令行参数 `ENV=staging` 动态切换测试环境（如测试 → 预发 → 生产），并验证配置是否生效。



### 代码示例

项目结构示例：

```text
project/
├── .env.test                 # 测试环境配置
├── .env.staging              # 预发环境配置
├── .gitignore                # 包含 .env*
├── config.py                 # 环境加载逻辑
├── conftest.py               # 测试夹具
├── requirements.txt
└── tests/
    ├── test_env_switch.py    # 环境验证测试
    └── test_login.py         # 实际业务测试
```



1. 准备多环境配置

   > 命令规范：
   >
   > - `.env` → 默认环境（通常为测试）
   > - `.env.{ENV}` → 特定环境配置（如 `.env.staging`）

   1. 创建`.env.staging` 文件（预发环境）

      ```ini
      # .env.staging
      BASE_URL=https://staging.example.com
      TEST_USERNAME=staging_user
      TEST_PASSWORD=StagingPass123!
      API_TIMEOUT=30
      ```

   2. 创建 `.env.test` 文件（测试环境）

      ```ini
      # .env.test
      BASE_URL=https://test.example.com
      TEST_USERNAME=test_user
      TEST_PASSWORD=TestPass123!
      API_TIMEOUT=15
      ```

      

2. 改造 `config.py` 支持环境切换

   > **关键点**：
   >
   > - `override=True`：确保新加载的变量覆盖已有值
   > - `find_dotenv(usecwd=True)`：从当前工作目录查找文件
   > - 返回字典便于调试

   ```Python
   # config.py
   import os
   from dotenv import load_dotenv, find_dotenv
   
   def load_config():
       """根据 ENV 环境变量加载对应配置"""
       env = os.getenv("ENV", "test").lower()  # 默认 test
       
       # 构建 .env 文件路径
       if env == "test":
           env_file = ".env.test"
       elif env == "staging":
           env_file = ".env.staging"
       elif env == "prod":
           env_file = ".env.prod"
       else:
           env_file = f".env.{env}"
       
       # 加载指定的 .env 文件
       env_path = find_dotenv(filename=env_file, usecwd=True)
       if env_path:
           load_dotenv(dotenv_path=env_path, override=True)
       else:
           print(f"警告: 未找到环境文件 {env_file}，使用默认配置")
       
       return {
           "ENV": env,
           "BASE_URL": os.getenv("BASE_URL"),
           "TEST_USERNAME": os.getenv("TEST_USERNAME"),
           "TEST_PASSWORD": os.getenv("TEST_PASSWORD"),
           "API_TIMEOUT": int(os.getenv("API_TIMEOUT", 10))
       }
   
   # 全局配置对象
   CONFIG = load_config()
   ```

3. 创建验证测试用例

   > 使用 `print`，因为
   >
   > - pytest 默认不显示 print 输出
   > - 加 `-s` 参数可查看：`pytest -s tests/test_env_switch.py`

   ```Python
   # tests/test_env_switch.py
   import pytest
   from config import CONFIG
   
   def test_environment_switch():
       """验证环境切换是否生效"""
       print(f"\n当前环境: {CONFIG['ENV']}")
       print(f"BASE_URL: {CONFIG['BASE_URL']}")
       print(f"用户名: {CONFIG['TEST_USERNAME']}")
       print(f"超时时间: {CONFIG['API_TIMEOUT']}s")
       
       # 根据环境做不同断言
       if CONFIG["ENV"] == "staging":
           assert "staging" in CONFIG["BASE_URL"]
           assert CONFIG["TEST_USERNAME"] == "staging_user"
           assert CONFIG["API_TIMEOUT"] == 30
       elif CONFIG["ENV"] == "test":
           assert "test" in CONFIG["BASE_URL"]
           assert CONFIG["TEST_USERNAME"] == "test_user"
           assert CONFIG["API_TIMEOUT"] == 15
       else:
           pytest.fail(f"未知环境: {CONFIG['ENV']}")
   ```

4. 执行验证命令

   1. 测试环境（默认）

      ```bash
      # 方式1：不指定 ENV（使用默认 test）
      pytest tests/test_env_switch.py -v -s
      
      # 方式2：显式指定 test
      ENV=test pytest tests/test_env_switch.py -v -s
      ```

   2. 预发环境

      ```bash
      # Linux / macOS
      ENV=staging pytest tests/test_env_switch.py -v -s
      ```

5. 高级验证（集成到实际测试）

   1. 在 `config.py` 中使用环境配置

      ```Python
      # conftest.py
      import pytest
      from selenium import webdriver
      from config import CONFIG
      
      @pytest.fixture(scope="function")
      def driver():
          """根据当前环境创建浏览器实例"""
          options = webdriver.ChromeOptions()
          options.add_argument("--headless=new")
          
          driver = webdriver.Chrome(options=options)
          # 使用环境特定的 BASE_URL
          driver.get(CONFIG["BASE_URL"])
          yield driver
          driver.quit()
      ```

   2. 实际业务测试

      ```Python
      # tests/test_login.py
      from config import CONFIG
      
      def test_login_with_env_specific_account(driver):
          """使用环境特定的账号登录"""
          # 这里会自动使用 staging 或 test 的账号
          username = CONFIG["TEST_USERNAME"]
          password = CONFIG["TEST_PASSWORD"]
          
          # 执行登录操作...
          assert "Dashboard" in driver.title
      ```

      

   3. 并行运行多环境测试

      ```bash
      # 同时验证两个环境（需要 xdist）
      pytest -n 2 \
        --dist=loadfile \
        -m "not slow" \
        --tb=short \
        ENV=test pytest tests/ & \
        ENV=staging pytest tests/
      ```

6. CI 兼容

   在GitHub Actions 中设置 `ENV: staging`（能正确加载配置）



## 终极技巧：一键切换环境脚本



创建 `run_test.sh`

```bash
# run_test.sh
ENV=${1:-test}  # 默认 test
echo "🚀 运行 $ENV 环境测试..."
ENV=$ENV pytest tests/ -v --tb=short
```



使用:

```bash
chmod +x run_test.sh
./run_test.sh staging  # 运行预发环境
./run_test.sh          # 运行测试环境（默认）
```





> 现在已经掌握：
>
> 动态环境切换 + 安全配置 + 跨平台兼容





