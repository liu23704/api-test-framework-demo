class AssertUtil:
    @staticmethod
    def assert_status_code(resp, expected):
        assert resp.status_code == expected, f"状态码不符: {resp.status_code} vs {expected}"
    
    @staticmethod
    def assert_text_contains(resp, expected_text):
        assert expected_text in resp.text, f"响应中未找到 {expected_text}"