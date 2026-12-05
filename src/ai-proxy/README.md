# 🤖 AI 프록시 (Cloudflare Workers)

GitHub Pages에서 "AI로 사업계획 쓰기", "AI 업종 추천", "AI 보완"을 쓰기 위한 작은 서버예요.
API 키를 페이지(Public 저장소)에 넣으면 누구나 볼 수 있어서, 키는 이 서버에만 보관해요.

```
브라우저(GitHub Pages) ──POST {prompt}──▶ Cloudflare Worker ──API 키──▶ Claude API
                       ◀──── {text} ─────                   ◀──────────
```

## 설치 (약 10분)
1. https://dash.cloudflare.com 가입 → **Workers & Pages** → **Create** → **Create Worker**
2. 이름 `kic-ai` → **Deploy** → **Edit code** → `worker.js` 내용을 전부 붙여넣기 → **Deploy**
3. **Settings → Variables and Secrets**
   - `ANTHROPIC_API_KEY` — 종류 **Secret**, 값: Claude Console에서 만든 API 키
   - `ALLOWED_ORIGINS` — 종류 **Text**, 값: `https://kic-helper.baseball122931.workers.dev,https://limujin1205.github.io` (쉼표로 여러 개)
   - (선택) `MODEL` — 기본 `claude-haiku-5-5`
4. Worker 주소 복사 (예: `https://kic-ai.아이디.workers.dev`)
5. `src/prototype/index.html`에서 `const AI_PROXY_URL="";` 줄을 찾아 따옴표 안에 주소 붙여넣기 → 커밋

## 확인
- 브라우저에서 Worker 주소를 바로 열면 `forbidden_origin`이 나오는 게 정상이에요 (허용한 페이지에서만 응답).
- GitHub Pages 페이지 상단에 **"AI 사용 가능"**이 초록색으로 뜨면 연결 완료예요.

## 비용·안전
- 허용한 주소(`ALLOWED_ORIGINS`)에서 온 요청만 받고, 요청 1건 최대 2만 자·응답 최대 1,500토큰으로 제한해요.
- Claude Console → **Limits**에서 월 사용 한도를 걸어 두세요 (예: $5).
- 시연이 끝나면 Console에서 API 키를 삭제하면 바로 막혀요.
