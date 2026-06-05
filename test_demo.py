import pytest
import yaml
import allure
from request_util import RequestUtil
from assert_util import AssertUtil

def load_cases():
    with open("data.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

@allure.feature("接口测试")
@allure.story("多种接口示例")
@pytest.mark.parametrize("case", load_cases())
def test_api(case):
    with open("config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    base_url = config["base_url"]
    full_url = base_url + case["url"]

    # 获取请求方法，默认为 POST
    method = case.get("method", "POST").upper()

    client = RequestUtil()
    
    with allure.step(f"{method} {case['name']}"):
        if method == "GET":
            # GET 请求的参数通常在 params 里，也可以直接用 json，但规范是 params
            # 这里我们兼容两种情况：如果用例里写了 params 就用 params，否则如果写了 data 就用 params（简单处理）
            params = case.get("params") or case.get("data")
            resp = client.get(full_url, params=params)
        elif method == "POST":
            # 判断使用 json 还是 form
            content_type = case.get("content_type", "json").lower()
            if content_type == "form":
                resp = client.post_form(full_url, data=case.get("data", {}))
            else:
                resp = client.post(full_url, json=case.get("data", {}))

        else:
            raise ValueError(f"不支持的请求方法: {method}")

    with allure.step("校验状态码"):
        AssertUtil.assert_status_code(resp, case["expected_status"])
    with allure.step("校验响应内容"):
        AssertUtil.assert_text_contains(resp, case["expected_text"])

    print(f"用例 '{case['name']}' 通过")