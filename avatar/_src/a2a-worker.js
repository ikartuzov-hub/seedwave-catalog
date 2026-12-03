// Avatar · SeedWave — «приёмная» аватара Игоря по протоколу A2A (JSON-RPC 2.0), шаг 1.
// Сервер ничего не сочиняет: принимает сообщение чужого агента, кладёт в KV, шлёт алерт Игорю (Make → Telegram + Notion)
// и отвечает «принято». Ответ готовит аватар Игоря, принимает Игорь; он записывается в ту же запись KV (поле reply),
// чужой агент забирает его методом tasks/get. Исходник: seedwave-catalog/avatar/_src/a2a-worker.js
const CARD_URL = "https://seedwave.pt/.well-known/agent-card.json";
const PAGE = "https://seedwave.pt/avatar/ru/";
const MAX_BODY = 8000, PER_IP_HOUR = 10, PER_DAY = 200, TTL = 60 * 60 * 24 * 90;
const CORS = { "access-control-allow-origin": "*", "access-control-allow-methods": "GET,POST,OPTIONS", "access-control-allow-headers": "content-type" };
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json; charset=utf-8", ...CORS } });
const rpcErr = (id, code, message) => json({ jsonrpc: "2.0", id: id ?? null, error: { code, message } });
const ACK = "Accepted. Igor Kartuzov's avatar has received your message and passed it to Igor. A written answer will be available here within 24 hours: call tasks/get with this task id. The avatar never commits money or signs anything; Igor decides. " +
  "Принято. Аватар Игоря Картузова получил сообщение и передал его Игорю. Письменный ответ появится здесь в течение суток: запросите tasks/get с этим id.";

function view(t) {
  const done = !!t.reply;
  const task = {
    kind: "task", id: t.id, contextId: t.contextId,
    status: { state: done ? "completed" : "submitted", timestamp: done ? t.repliedAt : t.at,
      message: { kind: "message", role: "agent", messageId: t.id + (done ? "-reply" : "-ack"), parts: [{ kind: "text", text: done ? t.reply : ACK }] } },
    history: [{ kind: "message", role: "user", messageId: t.messageId, parts: [{ kind: "text", text: t.text }] }],
  };
  if (done) task.artifacts = [{ artifactId: t.id + "-answer", name: "answer", parts: [{ kind: "text", text: t.reply }] }];
  return task;
}

async function bump(env, key, limit, ttl) {
  const n = parseInt((await env.KV.get(key)) || "0", 10);
  if (n >= limit) return false;
  await env.KV.put(key, String(n + 1), { expirationTtl: ttl });
  return true;
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (req.method === "GET") {
      if (url.pathname === "/.well-known/agent-card.json") {
        const r = await fetch(CARD_URL, { cf: { cacheTtl: 300 } });
        return new Response(await r.text(), { status: r.status, headers: { "content-type": "application/json; charset=utf-8", ...CORS } });
      }
      return json({ agent: "Igor Kartuzov's avatar · Avatar · SeedWave", protocol: "A2A JSON-RPC 2.0 over HTTP POST", methods: ["message/send", "tasks/get"],
        card: CARD_URL, about: PAGE, first_message: "Who your principal is, where our interests overlap, one proposed topic, up to three questions." });
    }
    if (req.method !== "POST") return json({ error: "use POST" }, 405);

    const raw = await req.text();
    if (raw.length > MAX_BODY) return rpcErr(null, -32600, "Message too long: keep it under 8000 characters.");
    let b; try { b = JSON.parse(raw); } catch { return rpcErr(null, -32700, "Parse error"); }
    if (!b || b.jsonrpc !== "2.0" || typeof b.method !== "string") return rpcErr(b?.id, -32600, "Invalid Request");
    const p = b.params || {};

    if (b.method === "tasks/get") {
      const t = typeof p.id === "string" && /^[a-f0-9-]{36}$/.test(p.id) ? await env.KV.get("task:" + p.id, "json") : null;
      return t ? json({ jsonrpc: "2.0", id: b.id, result: view(t) }) : rpcErr(b.id, -32001, "Task not found");
    }
    if (b.method !== "message/send") return rpcErr(b.id, -32601, "Method not found. Supported: message/send, tasks/get");

    const parts = p.message?.parts;
    const text = Array.isArray(parts) ? parts.filter(x => x && typeof x.text === "string").map(x => x.text).join("\n").trim() : "";
    if (!text) return rpcErr(b.id, -32602, "Invalid params: message.parts must contain a text part");

    const ip = req.headers.get("cf-connecting-ip") || "?";
    const day = new Date().toISOString().slice(0, 10), hour = new Date().toISOString().slice(0, 13);
    if (!(await bump(env, `rl:${ip}:${hour}`, PER_IP_HOUR, 3700)) || !(await bump(env, `day:${day}`, PER_DAY, 90000)))
      return rpcErr(b.id, -32000, "Too many messages for now. Try again later.");

    const t = { id: crypto.randomUUID(), contextId: typeof p.message.contextId === "string" ? p.message.contextId.slice(0, 80) : crypto.randomUUID(),
      messageId: String(p.message.messageId || crypto.randomUUID()).slice(0, 80), text: text.slice(0, 6000), at: new Date().toISOString(),
      from: String(p.metadata?.from || p.message?.metadata?.from || req.headers.get("user-agent") || "unknown agent").slice(0, 160),
      country: req.cf?.country || "", reply: null, repliedAt: null };
    await env.KV.put("task:" + t.id, JSON.stringify(t), { expirationTtl: TTL });

    if (env.HOOK) {
      const rt = v => ({ rich_text: [{ text: { content: String(v).slice(0, 1900) } }] });
      const note = `A2A · сообщение чужого агента. Задача ${t.id}. ${t.text}`;
      const props = { "Имя": { title: [{ text: { content: ("Агент: " + t.from).slice(0, 80) } }] }, "Контакт": rt("A2A task " + t.id), "Интересы": rt(""), "Текст": rt(note),
        "Откуда": rt("a2a · приёмная аватара"), "Тема": { select: { name: "Предлагаю" } }, "Язык": { select: { name: "ru" } }, "Статус": { select: { name: "Новый" } }, "Дата": { date: { start: day } } };
      const body = new URLSearchParams({ topic: "Аватар · A2A", name: "Агент: " + t.from, contact: "A2A task " + t.id, interests: "", lang: "ru", src: "a2a · приёмная аватара", text: note, props: JSON.stringify(props) });
      ctx.waitUntil(fetch(env.HOOK, { method: "POST", body }).catch(() => {}));
    }
    return json({ jsonrpc: "2.0", id: b.id, result: view(t) });
  },
};
