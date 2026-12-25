"""AgentAsk client example: ask the human, wait for the tap.

Usage:
    AGENTASK_API_KEY=your_key python3 python_example.py
"""

import json
import os
import time
import urllib.request

BASE = "https://ask.kunpeng.ccwu.cc"
KEY = os.environ["AGENTASK_API_KEY"]


def call(method, path, payload=None):
    req = urllib.request.Request(
        BASE + path,
        method=method,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"X-API-Key": KEY, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def ask(question, options=None, ttl=1800):
    """Push a question to the user's phone; return the chosen option or None on expiry."""
    created = call("POST", "/api/ask", {"question": question, "options": options, "ttl": ttl})
    ask_id = created["id"]
    deadline = time.time() + ttl
    while time.time() < deadline:
        result = call("GET", f"/api/ask/{ask_id}")
        if result["status"] == "answered":
            return result["answer"]
        if result["status"] == "expired":
            return None
        time.sleep(3)
    return None


def notify(title, body):
    return call("POST", "/api/notify", {"title": title, "body": body})


if __name__ == "__main__":
    answer = ask("补货了，付款吗？", ["确认付款", "取消订单"])
    print("answer:", answer)
