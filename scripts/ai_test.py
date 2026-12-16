#!/usr/bin/env python3
"""临时: 在 runner 上复现 ai_summarize 的调用环境"""
import importlib.util
import json
import os
import time
import urllib.request

print("=== env 检查 ===")
print("proxy env:", {k: v for k, v in os.environ.items() if "proxy" in k.lower()})
print("OPENAI_BASE_URL:", os.environ.get("OPENAI_BASE_URL"))
print("OPENAI_MODEL:", os.environ.get("OPENAI_MODEL"))
print("OPENAI_API_KEY:", (os.environ.get("OPENAI_API_KEY") or "")[:20] + "...")

print("\n=== 裸 urllib 调用 ===")
base_url = os.environ.get("OPENAI_BASE_URL", "").rstrip("/")
api_key = os.environ.get("OPENAI_API_KEY", "")
model = os.environ.get("OPENAI_MODEL", "")
payload = json.dumps({
    "model": model,
    "messages": [{"role": "user", "content": "回复:正常"}],
    "temperature": 0.7,
}).encode("utf-8")
req = urllib.request.Request(
    f"{base_url}/chat/completions", data=payload,
    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
)
t0 = time.time()
try:
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read()
        print(f"裸调用 OK {time.time()-t0:.1f}s")
        d = json.loads(body)
        c = d["choices"][0]["message"]
        print("content:", (c.get("content") or "")[:60])
except Exception as e:
    print(f"裸调用 FAIL {time.time()-t0:.1f}s: {type(e).__name__}: {e}")

print("\n=== import generate.py 后调 ai_summarize(真实函数) ===")
spec = importlib.util.spec_from_file_location("gen", "scripts/generate.py")
m = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(m)
except SystemExit:
    pass
t0 = time.time()
news = [("测试新闻标题AI", "https://example.com")]
r = m.ai_summarize(news)
print(f"ai_summarize 返回 {time.time()-t0:.1f}s:", (r[:150] if r else "None(失败)"))
