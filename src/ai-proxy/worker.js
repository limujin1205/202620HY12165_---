// 지산입주 도우미 AI 프록시 (Cloudflare Workers)
// GitHub Pages에서 Claude API를 부를 때 API 키를 숨기기 위한 중간 서버예요.
// 필요한 설정 (Cloudflare → Worker → Settings → Variables and Secrets)
//   ANTHROPIC_API_KEY : (Secret) Claude Console에서 만든 API 키
//   ALLOWED_ORIGINS   : (Text) 허용할 페이지 주소, 쉼표로 여러 개. 예) https://limujin1205.github.io
//   MODEL             : (Text, 선택) 기본 claude-haiku-5-5
//   ANTHROPIC_VERSION : (Text, 선택) 기본 2026-10-21 (Claude Console 예시와 같은 값)

const MAX_PROMPT = 20000;   // 요청 1건 최대 글자 수
const MAX_TOKENS = 4000;    // 응답 최대 토큰 (요청의 max_tokens는 이 값까지 허용)

export default {
  async fetch(req, env) {
    const origin = req.headers.get("Origin") || "";
    const allowed = (env.ALLOWED_ORIGINS || "").split(",").map(s => s.trim()).filter(Boolean);
    const ok = allowed.includes(origin);
    const cors = {
      "Access-Control-Allow-Origin": ok ? origin : (allowed[0] || ""),
      "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Vary": "Origin",
    };
    const json = (obj, status = 200) =>
      new Response(JSON.stringify(obj), { status, headers: { ...cors, "Content-Type": "application/json; charset=utf-8" } });

    if (req.method === "OPTIONS") return new Response(null, { headers: cors });
    if (!ok) return json({ error: "forbidden_origin" }, 403);
    if (req.method === "GET") return json({ ok: true, keySet: !!env.ANTHROPIC_API_KEY });
    if (req.method !== "POST") return json({ error: "method" }, 405);
    if (!env.ANTHROPIC_API_KEY) return json({ error: "no_api_key" }, 500);

    let body;
    try { body = await req.json(); } catch { return json({ error: "bad_json" }, 400); }
    const prompt = body && body.prompt;
    if (typeof prompt !== "string" || !prompt.trim() || prompt.length > MAX_PROMPT) return json({ error: "bad_prompt" }, 400);

    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: {
        "x-api-key": env.ANTHROPIC_API_KEY,
        "anthropic-version": env.ANTHROPIC_VERSION || "2026-10-21",
        "content-type": "application/json",
      },
      body: JSON.stringify({
        model: env.MODEL || "claude-haiku-5-5",
        max_tokens: Math.min(MAX_TOKENS, Math.max(256, +body.max_tokens || 2000)),
        messages: [{ role: "user", content: prompt }],
      }),
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) return json({ error: "upstream", status: r.status, detail: data?.error?.message || "" }, 502);
    const text = (data.content || []).filter(c => c.type === "text").map(c => c.text).join("");
    return json({ text, stop_reason: data.stop_reason || "" });
  },
};
