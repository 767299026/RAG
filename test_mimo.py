import httpx
import json

MIMO_BASE_URL = "https://token-plan-cn.xiaomimimo.com/v1"
MIMO_API_KEY = "tp-csjnsz8gwpwxr3g48jvozx9fwlnu9krge60l063snw6lfbs3"

# 测试1: 获取模型列表
print("=== 测试1: 获取模型列表 ===")
resp = httpx.get(
    f"{MIMO_BASE_URL}/models",
    headers={"Authorization": f"Bearer {MIMO_API_KEY}"},
    timeout=15
)
print(f"Status: {resp.status_code}")
data = resp.json()
if "data" in data:
    for m in data["data"][:10]:
        print(f"  - {m['id']}")
else:
    print(json.dumps(data, indent=2, ensure_ascii=False)[:500])

# 测试2: 聊天补全
print("\n=== 测试2: 聊天测试 ===")
resp = httpx.post(
    f"{MIMO_BASE_URL}/chat/completions",
    headers={
        "Authorization": f"Bearer {MIMO_API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "MiMo",
        "messages": [
            {"role": "user", "content": "你好，用一句话介绍你自己"}
        ],
        "max_tokens": 200
    },
    timeout=30
)
print(f"Status: {resp.status_code}")
if resp.status_code == 200:
    result = resp.json()
    print(f"回复: {result['choices'][0]['message']['content']}")
    print(f"模型: {result.get('model', 'unknown')}")
    if "usage" in result:
        print(f"Token用量: {result['usage']}")
else:
    print(resp.text[:500])
