import pytest
import yaml
import allure
from request_util import RequestUtil
from assert_util import AssertUtil

def load_cases():
    with open("data.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)   # 返回列表

@allure.feature("登录模块")
@allure.story("用户登录接口")
@pytest.mark.parametrize("case", load_cases())
def test_login(case):
    # 加载配置
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)
    base_url = config["base_url"]
    
    full_url = base_url + case["url"]
    client = RequestUtil()
    resp = client.post(full_url, json=case["data"])
    
    AssertUtil.assert_status_code(resp, case["expected_status"])
    AssertUtil.assert_text_contains(resp, case["expected_text"])
    
    # 打印用例名称，方便查看
    print(f"用例 '{case['name']}' 通过")