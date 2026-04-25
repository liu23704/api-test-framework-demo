import allure
import json
import requests
from datetime import datetime

class RequestUtil:
    def __init__(self):
        self.session = requests.Session()
    
    def post(self, url, **kwargs):
        # 打印请求开始时间
        start_time = datetime.now().strftime("%H:%M:%S")
        print(f"\n[{start_time}] 发起请求: POST {url}")
        print(f"请求参数: {kwargs.get('json', {})}")
        
        resp = self.session.post(url, **kwargs)
        
        # 打印响应信息
        end_time = datetime.now().strftime("%H:%M:%S")
        print(f"[{end_time}] 响应状态码: {resp.status_code}")
        print(f"响应内容前200字符: {resp.text[:200]}")

        # 在发送请求后，将请求和响应附加到报告
        allure.attach(json.dumps(kwargs.get('json', {}), indent=2), name="请求体", attachment_type=allure.attachment_type.JSON)
        allure.attach(str(resp.status_code), name="状态码", attachment_type=allure.attachment_type.TEXT)
        allure.attach(resp.text[:500], name="响应体(前500字符)", attachment_type=allure.attachment_type.TEXT)
        return resp