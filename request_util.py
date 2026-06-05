import allure
import json
import requests
from datetime import datetime

class RequestUtil:
    def __init__(self):
        self.session = requests.Session()
    
    def _request(self, method, url, **kwargs):
        # 记录开始时间（控制台日志保留）
        start_time = datetime.now().strftime("%H:%M:%S")
        print(f"\n[{start_time}] 发起请求: {method.upper()} {url}")

        # 准备请求信息用于 Allure 附件
        req_info = f"{method.upper()} {url}\n"
        if 'params' in kwargs:
            req_info += f"Params: {kwargs['params']}\n"
            print(f"请求参数(params): {kwargs['params']}")
        if 'json' in kwargs:
            req_info += f"JSON Body: {kwargs['json']}\n"
            print(f"请求体(json): {kwargs['json']}")
        elif 'data' in kwargs:
            req_info += f"Data Body: {kwargs['data']}\n"
            print(f"请求体(data): {kwargs['data']}")

        # 附加请求信息到 Allure
        allure.attach(req_info, name="请求详情", attachment_type=allure.attachment_type.TEXT)

        # 发送请求
        resp = self.session.request(method, url, **kwargs)

        # 控制台打印响应
        end_time = datetime.now().strftime("%H:%M:%S")
        print(f"[{end_time}] 响应状态码: {resp.status_code}")
        print(f"响应内容前200字符: {resp.text[:200]}")

        # 准备响应信息用于 Allure 附件
        resp_info = f"Status Code: {resp.status_code}\n"
        resp_info += f"Response Body:\n{resp.text[:1000]}"  # 限制长度避免太大
        allure.attach(resp_info, name="响应详情", attachment_type=allure.attachment_type.TEXT)

        return resp

    def get(self, url, **kwargs):
        return self._request('get', url, **kwargs)

    def post(self, url, **kwargs):
        return self._request('post', url, **kwargs)

    def post_form(self, url, data=None, **kwargs):
        #"""发送 application/x-www-form-urlencoded 格式的 POST 请求"""
        return self.session.post(url, data=data, **kwargs)

    def put(self, url, **kwargs):
        return self._request('put', url, **kwargs)

    def delete(self, url, **kwargs):
        return self._request('delete', url, **kwargs)