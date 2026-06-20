import os
import urllib.request
import json

url = "https://api.anthropic.com/v1/messages"
api_key = os.environ["ANTHROPIC_API_KEY"]
headers = {
    "Content-Type": "application/json",
    "x-api-key": f"${api_key}",
}
body = json.dumps({
    "model" : "claude-sonnet-4-6",
    "max_tokens" : 1024,
    "messages": [{"role": "user", "content": "What is a neural network in one sentence?"}],
}).encode()

req = urllib.request.Request(url, data=body, headers=headers, method="POST")
with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())
    print(result["content"][0]["text"])
