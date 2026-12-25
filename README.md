# AgentAsk

**Human-in-the-loop confirmation for AI agents.** Your agent asks, the question is pushed to your phone (WeChat / Telegram / Bark) with tap-to-answer buttons, and the answer returns to the agent so it can keep working. If you don't answer in time, the agent stops instead of guessing.

**AI 需要你拍板时，推到手机，你点一下，答案自动回到 AI 手里。**

- Website / 注册: https://ask.kunpeng.ccwu.cc
- Docs / 接入说明: https://ask.kunpeng.ccwu.cc/docs
- Remote MCP endpoint: `https://ask.kunpeng.ccwu.cc/mcp`
- Free tier: 100 asks/month, one receiving channel. Member: 5000/month, multi-channel failover.
- 免费每月 100 次、一种接收方式；会员每月 5000 次、多渠道自动切换（一条发失败切下一条）。

This repository contains client examples and integration docs only. The hosted service itself is closed-source.
本仓库只放客户端示例和接入文档，托管服务本身不开源。

## Quick start

1. Register at https://ask.kunpeng.ccwu.cc and bind one receiving channel (WeChat QR scan, Telegram, or Bark). No PushPlus token needed for WeChat.
2. Copy your API key from the dashboard.
3. Give the key to your agent, or call the API yourself.

注册后扫码绑定微信（不用填 token），在控制台复制 API Key，交给你的 AI 即可。

## MCP

Point any MCP client at the remote endpoint with your API key as a Bearer token:

```json
{
  "mcpServers": {
    "agentask": {
      "url": "https://ask.kunpeng.ccwu.cc/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

Tools:

| Tool | What it does |
| --- | --- |
| `ask` | Push a question with 2-6 option buttons to the user's phone. Returns an `id`. |
| `check` | Poll the result: `pending` / `answered` / `expired`, plus the chosen `answer`. |
| `notify` | One-way notification, no answer needed. |

## REST API

Ask:

```bash
curl -X POST https://ask.kunpeng.ccwu.cc/api/ask \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"question": "补货了，付款吗？", "options": ["确认付款", "取消订单"], "ttl": 1800}'
```

Response: `{"id": "...", "url": "...", "pushed_via": "pushplus", "expires_in": 1800}`

Check the answer (poll every few seconds, or pass a `webhook` URL when asking):

```bash
curl https://ask.kunpeng.ccwu.cc/api/ask/<id> -H "X-API-Key: YOUR_API_KEY"
# {"status": "answered", "answer": "确认付款"}
```

Notify only:

```bash
curl -X POST https://ask.kunpeng.ccwu.cc/api/notify \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "任务完成", "body": "部署成功"}'
```

Notes:

- `options`: 2-6 button labels, default `["同意", "拒绝"]`. `ttl`: seconds, default 1800, max 86400.
- Send an `Idempotency-Key` header (or `idempotency_key` in MCP) so retries don't push twice.
- Errors: `401` bad key, `402` monthly quota used up, `403` account unavailable, `422` content rejected, `429` rate limited (120/min). Body is `{"error": "reason"}`.

Runnable examples: [examples/python_example.py](examples/python_example.py), [examples/js_example.mjs](examples/js_example.mjs).

## Why

Agents increasingly act on your behalf: paying, deleting, deploying, ordering. Single-direction notification tools (PushPlus, ServerChan, Bark) can tell you something happened, but the agent can't ask you and wait for the answer. AgentAsk is that missing two-way step, with delivery retry, multi-channel failover, one-time answer links, and expiry so a stale question can't be answered late.

## License

Examples and docs in this repository: MIT. The hosted AgentAsk service is a separate commercial service.
