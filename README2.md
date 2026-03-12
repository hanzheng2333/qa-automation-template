将该项目 扩展为 Web UI 自动化测试模板（基于pytest+Selenium+Page Object Model）
包含：
- 清晰的POM架构
- 浏览器管理（Chrome/Firefox）
- 显示等待、元素高亮、失败自动截图
- Allure 报告集成（带步骤、截图）
- 多环境支持（可选）
- GitHub Actions CI 配置
- 使用真实可测网站（无需自建后端）

项目名称：web-ui-automation-template

一、项目结构

在原模板的基础上，增加
```bash
web-ui-automation-template/
├── pages/                      # Page Object 模型
│   ├── base_page.py            # 基础页面类（封装通用操作）
│   └── login_page.py           # 登录页示例
├── utils/
│   └── driver_factory.py       # 浏览器驱动管理   

```