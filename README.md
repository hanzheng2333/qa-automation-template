 
从零开始创建一个pytest automation framework for API/UI testing


包含：
- 清晰的项目结构
- 多环境支持（dev/staging/prod）———— 通过 config/settings.py 配置
- 标记管理（smoke/regression）———— 通过 pytest.ini 配置
- Allure报告集成 (每次 PR 或 push 到 main 分支，自动运行冒烟测试并生成 Allure 报告) ———— 配置在 .github/workflows/ci.yml
- GitHub Actions CI配置 ———— 配置在 .github/workflows/ci.yml
- 并行执行 & 失败重跑 (自动重跑失败用例 1 次，间隔 2 秒) ———— 配置在 pytest.ini
- API测试实例（可轻松替换为UI）———— 配置在 api/ 目录下，每个API对应一个client类，封装请求逻辑。
- 测试用例（可轻松替换为UI测试）———— 配置在 tests/ 目录下，每个测试用例对应一个测试函数，使用pytest.mark 标记。


项目名称：qa-automation-template

# 项目结构

```bash
qa-automation-template/
├── conftest.py                 # 全局 fixture + 命令行参数
├── pytest.ini                  # pytest 配置
├── requirements.txt            # 依赖
├── config/
│   └── settings.py             # 环境配置加载
├── api/
│   └── user_client.py          # API 封装示例
├── tests/
│   ├── test_user_api.py        # 测试用例
│   └── __init__.py             # 空文件，确保python 包识别
├── .github/workflows/
│   └── ci.yml                  # GitHub Actions 配置
└── README.md                   # 项目说明（含运行命令）
```

# 步骤

1.创建本地项目目录：
```bash
mkdir qa-automation-template && cd qa-automation-template
```

2. 依次创建项目文件（使用VScode 或PyCharm）

3. 在本地执行冒烟测试，并生成报告
```bash
# 安装 dependencies
pip3 install -r requirements.txt
# 本地执行冒烟测试（staging enviroment）
pytest -m smoke --env=staging

# 生成可视化报告（需先安装Allure CLI）
pytest --alluredir=./allure-results
allure serve ./allure-results
```

4. 初始化Git并推送到GitHub，CI自动触发！
```bash
# 初始化本地 Git
git init
git add .
git commit -m "feat: initial pytest automation framework"

# 在 GitHub 上手动创建一个新仓库
# （登录GitHub账号-- 点击右上角+ “New repository” --仓库名：qa-automation-template）-- 初始化时不要勾选“Add a README”(我们将用代码覆盖)-- 点击Create repository

# 然后关联并推送（替换 YOUR_USERNAME）
git remote add origin https://github.com/YOUR_GitHub_USERNAME/qa-automation-template.git
git branch -M main
git push -u origin main

```

> 如果是从GitHub仓库中创建这个项目，步骤应该如下：
> 1. 在GitHub上新建仓库
> 2. 本地克隆并初始化项目
> ```bash
> # 替换成你的 GitHub 用户名
> git clone https://github.com/your-github-username/qa-automation-template.git
> cd qa-automation-template
> ```
> 3. 在PyCharm 编写相关代码文件
> 4. 提交到GitHub
> ```bash
> # 创建目录结构
> mkdir -p config api tests .github/workflows
> #  将上述文件保存到对应路径后，执行：
> git add .
> git commit -m "feat: init pytest automation framework"
> git branch -M main
> git push -u origin main
> ```





| Purpose         | Command                               |
| --------------- | ------------------------------------- |
| Local debug     | `pytest -v -s tests/test_user_api.py` |
| Smoke test      | `pytest -m smoke --env=staging`       |
| Full regression | `pytest -m regression --env=prod`     |
| Parallel run    | `pytest -n 4`                         |
| CI (GitHub)     | Push to `main` or open PR             |





# 扩展建议

1. 这个模板已涵盖 测试开发初级岗位 90%的技术要求，只需在此基础上：

  - 替换为你自己的业务逻辑（如电商登录、订单流程）
  - 补充更多测试场景
  - 优化报告细节（如加截图、日志）

2. 在简历中放这个链接（确保README清晰、代码简洁）

   

3. 扩展为Web UI测试（Selenium + POM）
  安装Selenium（用Selenium替换user_client.py），新增pages目录（Page Object.py和test_login_ui.py）

4. 添加更多业务尝尽：如登录、下单、支付等

5. 展示性能
  加一个 test_performance.py，用 locust 或 pytest-benchmark。

6. 支持YAML用例
  用 PyYAML 读取 data/test_cases.yaml

7. 加日志 （可添加- 日志记录、数据驱动测试、数据库断言等）
  在 conftest.py 中配置 logging

8. 部署报告
  用 GitHub Pages 发布 Allure 报告（需额外配置）

9. 简历怎么写？
  “基于 pytest 搭建自动化测试框架，支持多环境切换、标记分层执行、Allure 报告生成，并集成 GitHub Actions 实现 CI 自动验证，覆盖核心业务 80% 主干流程。”



