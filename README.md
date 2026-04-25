# 接口自动化测试框架（学习实践）

基于 Python + Pytest + Requests + Allure 的轻量级接口自动化测试框架，支持数据驱动、多环境切换、日志及可视化报告。

## 功能特性
- 数据与代码分离：用例写在 YAML 文件中，易于维护
- 多环境支持：通过 config.yaml 一键切换 base_url
- 请求/断言封装：统一的请求工具和断言工具
- 参数化执行：一个 YAML 管理多个用例，pytest 自动生成独立测试
- 可视化报告：集成 Allure 生成包含步骤、请求响应的报告

## 运行方式
1. 安装依赖：`pip install pytest requests pyyaml allure-pytest`
2. 安装 Allure 命令行工具（可选，用于生成报告）
3. 执行测试并生成报告：
   ```bash
   pytest test_demo.py --alluredir=./allure_results
   allure generate ./allure_results -o ./allure_report --clean
   allure open ./allure_report