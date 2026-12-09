# 💻 소스 코드 (Source Code)

| 폴더 | 내용 | 실행 |
|---|---|---|
| [`prototype/`](prototype/) | **산단EASY 본 서비스** — `index.html` 한 파일(HTML·CSS·JS), 업데이트 내역 `CHANGELOG.md` | 브라우저로 열기 / GitHub Pages |
| [`ai-proxy/`](ai-proxy/) | GitHub Pages에서 AI(사업계획·업종 보완·챗봇)를 쓰기 위한 Cloudflare Worker. API 키는 Worker의 Secret에만 보관 | Cloudflare Workers |
| [`hwpx-template/`](hwpx-template/) | 결과 서류(HWPX) 템플릿과 만드는 스크립트. 만든 결과는 `prototype/index.html` 안에 base64로 들어가 있음 | Python (`build_tpl.py`) |
| [`ip-monitor/`](ip-monitor/) | 3차 회의에서 비교한 후보 주제(지식재산권 사후관리) 실험물. 본 서비스와 별개 | Node.js |

- 자동 회귀 테스트: 저장소 맨 위 [`tests/`](../tests/)
- 설계와 실제 구현이 어떻게 달라졌는지: [`docs/design/`](../docs/design/)
- 별도 프롬프트 파일은 없어요. AI 프롬프트는 `prototype/index.html` 안의 `aiCheck`·사업계획·`chatAsk` 함수에 들어 있어요.
