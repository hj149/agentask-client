// AgentAsk client example: ask the human, wait for the tap.
// Usage: AGENTASK_API_KEY=your_key node js_example.mjs

const BASE = "https://ask.kunpeng.ccwu.cc";
const KEY = process.env.AGENTASK_API_KEY;

async function call(method, path, payload) {
  const resp = await fetch(BASE + path, {
    method,
    headers: { "X-API-Key": KEY, "Content-Type": "application/json" },
    body: payload ? JSON.stringify(payload) : undefined,
  });
  return resp.json();
}

export async function ask(question, options, ttl = 1800) {
  const created = await call("POST", "/api/ask", { question, options, ttl });
  const deadline = Date.now() + ttl * 1000;
  while (Date.now() < deadline) {
    const result = await call("GET", `/api/ask/${created.id}`);
    if (result.status === "answered") return result.answer;
    if (result.status === "expired") return null;
    await new Promise((r) => setTimeout(r, 3000));
  }
  return null;
}

export async function notify(title, body) {
  return call("POST", "/api/notify", { title, body });
}

const answer = await ask("补货了，付款吗？", ["确认付款", "取消订单"]);
console.log("answer:", answer);
