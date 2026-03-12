有关于 CI/CD 配置放在 .github/workflows/ci.yml 文件中。

配置文件详解：
- name 工作流名称：QA Automation CI 
- on 触发条件：push 或 pull_request 事件 
- jobs 定义任务集合 
- test 具体任务名称 
- runs-on 运行环境：最新版 Ubuntu 
- steps 任务步骤列表


这段代码的工作流程是：
1. 当有代码 push 或 pull request 时触发
2. 在 Ubuntu 环境中执行测试
3. 自动安装依赖并运行冒烟测试
4. 生成并上传 Allure 报告
5. 可以在 GitHub Actions 页面查看执行结果和报告