import os
import urllib.request
import json

url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
DASHSCOPE_API_KEY=os.environ["DASHSCOPE_API_KEY"]

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {DASHSCOPE_API_KEY}"
}
body = json.dumps({
    "model": "qwen3.7-plus",
    "max_tokens": 256,
    "messages": [{"role": "user", "content": "What is a neural network in one sentence?"}],
}).encode()

"""
注意QWen的返回格式：{"model":"qwen3.7-plus","id":"chatcmpl-04e18e61-6f21-9463-a894-0ac86dd1901e",
                     "choices":[
                      {"message":
                      {"content":"我是人工智能助手，很高兴为您服务。请问有什么我可以帮您的吗？"
                      ......
"""
req = urllib.request.Request(url, data=body, headers=headers, method="POST")
with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())

    print(result["choices"][0]["message"]["content"])
