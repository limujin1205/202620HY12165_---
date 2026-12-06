<div align="center">

<img src="docs/promotion/images/2026-12-06-sandan-easy-logo.jpg" width="420" alt="산단EASY 로고">

<h3>서울 산업단지·지식산업센터, 입주 가능한지 3분 만에</h3>

<p>주소·공간 용도·업종을 넣으면 <b>입주 가능성 판정</b>부터 <b>팩토리온 입주계약 신청서(DOCX)</b>와 <b>공장배치도</b>까지 한 번에 만들어 드립니다.</p>

<a href="https://limujin1205.github.io/202620HY12165_---/src/prototype/"><img src="https://img.shields.io/badge/%EC%82%B0%EB%8B%A8EASY_%EB%B0%94%EB%A1%9C%EA%B0%80%EA%B8%B0-034bcc?style=for-the-badge&logo=googlechrome&logoColor=white" alt="산단EASY 바로가기"></a>
<a href="https://youtube.com/shorts/3XUi8kqBRu4?si=sLLUynKYgE5wrBan"><img src="https://img.shields.io/badge/30%EC%B4%88_%EC%88%8F%ED%8F%BC_%EC%98%81%EC%83%81-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="30초 숏폼 영상"></a>
<a href="https://blog.naver.com/eojinlee-/224506141083"><img src="https://img.shields.io/badge/%EB%84%A4%EC%9D%B4%EB%B2%84_%EB%B8%94%EB%A1%9C%EA%B7%B8-03C75A?style=for-the-badge&logo=naver&logoColor=white" alt="네이버 블로그 홍보 글"></a>

<br>

<img src="https://img.shields.io/badge/version-v0.13-80d126?style=for-the-badge" alt="v0.13">
<img src="https://img.shields.io/badge/license-MIT-062052?style=for-the-badge" alt="MIT License">
<a href="https://github.com/limujin1205/202620HY12165_---/stargazers"><img src="https://img.shields.io/github/stars/limujin1205/202620HY12165_---?style=for-the-badge&color=80d126&logo=github" alt="GitHub stars"></a>

<br><br>

#### ▶ 30초 숏폼으로 먼저 보기

https://github.com/user-attachments/assets/cbd6fdf9-a86d-495c-93cf-99d97c9a4b9e

</div>

---

## 💡 왜 만들었나요

지식산업센터·산업단지에 입주하려면 **주소(산단 안/밖)** · **공간 용도(전유부 용도)** · **업종(KSIC)** 세 가지가 동시에 맞아야 합니다. 그런데 확인해야 할 근거는 산업집적법 시행령 제6조·제36조의4, 산업단지 관리기본계획, 구청별 고시로 흩어져 있고, 통과하더라도 팩토리온 신청서에는 필수 항목만 20개가 넘습니다.

- **입주 가능 여부를 직접 확인하기 어렵습니다** — 토지이음·세움터·통계분류포털·관리기본계획을 각각 찾아 대조해야 합니다.
- **서류 작성이 오래 걸립니다** — 팩토리온 입주계약 신청서는 탭마다 같은 정보를 다시 물어보고, 실수하면 반려됩니다.
- **공장배치도는 손으로 그립니다** — 면적 합계를 신청서와 맞춰 적어야 하는 구비서류입니다.

산단EASY는 이 세 가지를 **한 화면의 6단계**로 줄였습니다. 가입·설치 없이 브라우저에서 바로 씁니다.

---

## ✨ 핵심 기능

| | 기능 | 무엇을 해 주나요 |
| :--: | :--- | :--- |
| 🏭 | **서울 산단 입지 판정** | 주소만 넣으면 산업단지 **안/밖/확인 필요**를 가르고, 서울디지털국가산업단지의 구역(산업시설·지원시설·공공시설·녹지)까지 짚어 줍니다. 지식산업센터 381곳은 목록에서 골라도 됩니다. |
| 🔎 | **KSIC-11 업종 추천·판정** | 사업 설명을 넣으면 1,174개 업종 해설서(설명·예시·제외)와 대조해 **후보 업종 3~4개**를 근거와 함께 제안하고, 시행령 제6조·제36조의4와 관리기본계획 기준으로 **입주 가능 범주 / 조건부 가능 / 관할 기관 인정 필요 / 판단 보류 / 입주 어려움**으로 판정합니다. 제10차→제11차 코드 변환(125건)과 복수 업종(최대 3개)도 지원합니다. |
| 📄 | **팩토리온 입주계약 신청서 자동 작성** | 앞 단계 입력값으로 **[신청사항]·[사업계획서]·[구비서류]** 탭을 채우고, 빈 필수 칸은 "입력 필요"로 표시한 **DOCX 작성본**을 받습니다. 산단공 서식 묶음(별지 제25호·제2호의2·제7호 등) **xlsx**도 같은 값으로 자동 채워집니다. |
| 📐 | **공장배치도 그리기** | 전체 면적과 가로 길이만 입력하면 1m 격자 도면이 열립니다. 제조시설·생산설비·창고·사무실·휴게실 박스를 끌어서 배치하면 **면적 합계가 신청서에 반영**되고, 제목·치수·범례가 들어간 **PNG**로 저장됩니다. |
| 🔠 | **큰 글씨 · 간편 모드** | 글자를 100% / 115% / 130%로 키우고, **간편 모드**에서는 법령 근거 대신 "결론 한 줄 + 할 일"만 크게 보여 줍니다. 문의처에는 **120 다산콜 전화하기** 버튼이 붙습니다. |

> AI 기능(사업계획 초안, 업종 AI 추천)은 GitHub Pages에서도 동작합니다 — API 키는 Cloudflare Worker에만 두고 페이지에는 넣지 않습니다. 설치 방법: [`src/ai-proxy/README.md`](src/ai-proxy/README.md)

---

## 🖼 화면 미리보기

| 첫 화면 | 사전검토 결과·신청서 | 공장배치도 |
| :---: | :---: | :---: |
| <img src="docs/promotion/images/2026-12-06-sandan-easy-screen-start.jpg" width="330" alt="산단EASY 첫 화면"> | <img src="docs/promotion/images/2026-12-06-sandan-easy-screen-result.jpg" width="330" alt="사전검토 결과와 신청서 작성 화면"> | <img src="docs/promotion/images/2026-12-06-sandan-easy-screen-layout.jpg" width="330" alt="공장배치도 그리기 화면"> |

> 상단의 **시연용 예시**(SW 기업 / 소주 양조)를 누르면 입력 없이 결과·서류 단계까지 바로 볼 수 있습니다.

---

## 🧭 사용 흐름 (6단계)

1. **사업 유형** — 제조업 / 비제조업 / 둘 다 / 잘 모르겠어요(사업 설명으로 추천)
2. **입주 위치** — 서울 주소 입력 → 산단 안 / 밖 / 확인 필요, 산단명·구역
3. **공간 용도** — 지식산업센터는 동·호 전유부 용도, 일반 건축물은 동·층 용도
4. **업종 검토** — 사업 내용으로 업종 추천 → KSIC 제11차 코드로 입주 가능 범주 판정
5. **결과·서류** — 사전검토 요약, 관할 문의처, 신청서 작성본(DOCX) · 산단공 서식(xlsx) · 구비서류 체크리스트 · 이어질 민원
6. **공장배치도** — 면적 입력 → 박스 배치 → 신청서 반영 · PNG 저장

> 산업단지 **밖**은 서식이 달라서 신청서를 만들지 않고, 관할 구청 문의처만 안내합니다. 실제 신청은 [팩토리온](https://www.factoryon.go.kr)에서 합니다.

---

## 📚 근거 자료

| 구분 | 자료 |
| :--- | :--- |
| 법령 | 산업집적활성화 및 공장설립에 관한 법률 · 시행령(2026.9.18.) · 시행규칙(2026.4.9.) — [`docs/research/laws/`](docs/research/laws/) |
| 산단 계획 | 한국수출(서울디지털) 국가산업단지 관리기본계획(산업통상부고시 제2026-042호) |
| 업종 | 한국표준산업분류 제11차 해설서(통계청 고시 제2024-203호) · 제11차-제10차 연계표(통계분류포털) |
| 센터 현황 | 서울특별시 지식산업센터 현황(2026.02. 기준) |
| 서식 | 산단공 입주계약 신청 서식 묶음(별지 제25호·제2호의2·제7호 등), 팩토리온 신청 화면 항목 |

정리본: [`docs/research/2026-11-24-industrial-cluster-law-summary.md`](docs/research/2026-11-24-industrial-cluster-law-summary.md) · [`docs/research/2026-11-24-ksic11-eligibility-mapping.md`](docs/research/2026-11-24-ksic11-eligibility-mapping.md)

---

## 🗺 프로젝트 진행 과정

| 시기 | 단계 | 내용 |
| :--- | :--- | :--- |
| 2026-11-11 | **1차 킥오프** | 4인 온라인 회의. 업종(표준산업분류) 기반 산업·기업 분석 도구로 1차 방향 결정 |
| 2026-11-18 | **2차 회의 — 지식산업센터 입주지원** | 센터 검색 → 입주 적합성 판별 → 신청서 작성(3→1→2) 흐름으로 범위 확정, 웹 프로토타입 제작 시작 |
| 2026-11-21 ~ 11-26 | **법령·KSIC-11 리서치 및 서울 산단 확장 (v0.6 ~ v0.9)** | 산업집적법 시행령 제6조 업종 매핑, KSIC 제11차 조회 JSON·해설서 연결, 서울 산업단지(계획입지)까지 범위 확대, 팩토리온 입주계약 신청서·산단공 서식 반영 |
| 2026-11-25 | **3차 회의 — 주제 최종 확정** | 후보 3개(부동산·지식재산권·기존 주제) 비교 끝에 기존 주제(산업단지 민원 사전검토)로 최종 확정, 제출 서류 작성까지 범위 확대 |
| 2026-12-02 ~ 12-05 | **피드백 반영·공장배치도·AI 프록시·GitHub Pages (v0.10 ~ v0.12)** | 팀 피드백 12건 중 9건 반영, 공장배치도 단계 추가, 브라우저에서도 AI가 동작하도록 Cloudflare Worker 프록시 연결, GitHub Pages 배포 |
| 2026-12-06 | **시작 화면·산단EASY 리브랜딩·큰 글씨/간편 모드 (v0.13) + 홍보** | 서비스명·로고 확정, 시작 화면과 글자 크기·간편 모드 추가. 숏폼 홍보영상 제작 후 유튜브·블로그 업로드 |

자세한 변경 내역은 [CHANGELOG](src/prototype/CHANGELOG.md)에서 확인할 수 있습니다.

---

## 🛠 기술 스택

| 영역 | 사용 기술 |
| :--- | :--- |
| 앱 | **HTML/CSS/JavaScript 단일 파일**(`src/prototype/index.html`) — 설치·빌드 없이 브라우저에서 실행, GitHub Pages 배포 |
| 문서 생성 | 브라우저에서 DOCX · xlsx · PNG 직접 생성(서버 저장 없음), 입력값은 사용자 브라우저에만 보관 |
| AI | Claude API + **Cloudflare Workers** 프록시(`src/ai-proxy/`) — API 키는 Worker 비밀값에만 저장, 허용한 페이지에서 온 요청만 처리 |
| 데이터 | 공공 데이터(산업집적법·시행령, 관리기본계획, KSIC 제11차 해설서·연계표, 서울시 지식산업센터 현황)를 JSON/내장 데이터로 정리 |
| 협업 | GitHub 이슈·회의록 기반 기록, `GUIDE.md`로 깃허브가 처음인 팀원 온보딩 |

---

## 🗂 저장소 폴더 구조 (Project Structure)

과정 50% 평가 기준에 맞춰 모든 고민과 회의, 조사 과정이 체계적으로 아카이빙됩니다.

```text
├── 📘 GUIDE.md                  # 깃허브 초보 팀원을 위한 작성 가이드 (필독!)
├── 📁 docs/                     # 프로젝트 기획 및 진행 문서
│   ├── 📁 meetings/             # 주차별/일자별 회의록
│   ├── 📁 research/             # 법령·KSIC·업종 판정 리서치 (laws/ 원문 PDF 포함)
│   ├── 📁 ideas/                # 브레인스토밍 및 아이디어 평가표
│   └── 📁 promotion/            # 홍보 전략·숏폼 영상·로고·화면 이미지
├── 📁 src/
│   ├── 📁 prototype/            # 산단EASY 본 서비스 (index.html 단일 파일, CHANGELOG)
│   ├── 📁 ai-proxy/             # GitHub Pages용 AI 프록시 (Cloudflare Workers)
│   └── 📁 ip-monitor/           # 후보 주제 실험물 (지식재산권 사후관리)
└── 📄 index.html                # GitHub Pages 진입점 → src/prototype/
```

---

## 📝 팀 회의록 (Meeting Records)

- [2026-11-11 1차 아이디어 회의록 (킥오프)](docs/meetings/2026-11-11-1차-아이디어-회의록.md) — 4인 전원 참석, 업종(표준산업분류 코드) 기반 산업·기업 분석 도구로 1차 방향 결정
- [2026-11-11 1차 회의 번외 (사후 아이디어 논의 정리)](docs/meetings/2026-11-11-1차-회의-번외-카톡-논의.md) — 킥오프 직후 차별화 구체화 및 서브 대안(결재 시뮬레이터) 아이디어 검토
- [2026-11-18 2차 서면 회의록 (카톡 논의 정리)](docs/meetings/2026-11-18-2차-서면-회의록-카톡-논의.md) — 11/12~11/18 주제 재검토, 신규 대안(장비 라벨 OCR, PassMyDraft) 및 공개 데이터셋 탐색
- [2026-11-18 2차 회의록 (지식산업센터 입주 지원 서비스)](docs/meetings/2026-11-18-2차-회의록-지식산업센터-입주지원.md) — 4인 전원 참석, 주제를 지식산업센터 입주 신청 지원으로 확정하고 흐름 3→1→2 프로토타입으로 범위 축소·역할 분담
- [2026-11-25 3차 회의록 (주제 확정)](docs/meetings/2026-11-25-3차-회의록-주제-확정.md) — 4인 전원 참석, 후보 주제 3개(부동산·지식재산권·기존 주제) 비교 끝에 기존 주제(산업단지 민원 사전검토)로 최종 확정, 제출용 서류 작성까지 범위 확대

---

## 🗓 마일스톤 및 진행 현황 (Roadmap)

- [x] **1단계: 깃허브 저장소 개설 및 협업 환경 구축**
- [x] **2단계: 팀원 현업 문제점 도출 및 1차 아이디어 방향 결정** ([1차 회의록](docs/meetings/2026-11-11-1차-아이디어-회의록.md))
- [x] **3단계: 페르소나 정의 및 업무 프로세스 분석** (`docs/research/`, 고객여정지도·포지셔닝 맵)
- [x] **4단계: 서비스 프로토타입/MVP 개발 및 배포** — v0.13, [체험 링크](https://limujin1205.github.io/202620HY12165_---/src/prototype/) 운영 중
- [ ] **5단계: 사내 및 동종업계 홍보 활동 및 실사용자 피드백 수집** — 숏폼 영상·유튜브·블로그 업로드 완료, 피드백 수집 중
- [ ] **6단계: 최종 결과물 정리 및 깃허브 제출**

---

## 👥 팀원 소개

| 이름 | GitHub ID | 비고 |
| :--- | :--- | :--- |
| 임유진 | [@limujin1205](https://github.com/limujin1205) | |
| 김민정 | [@apricity57-del](https://github.com/apricity57-del) | |
| 이어진 | [@LEEEOJ](https://github.com/LEEEOJ) | |
| 이동구 | [@circlerm](https://github.com/circlerm) | |

- **과목**: 인간-인공지능 서비스 협업설계 (202620HY12165)
- **라이선스**: MIT License — 영업 비밀 및 사내 기밀 정보 일체 배제
- **피드백·문의**: [이슈](https://github.com/limujin1205/202620HY12165_---/issues)로 남겨 주세요. 써 보시고 불편한 점, 틀린 판정, 필요한 기능 모두 환영합니다.

---

## 📢 홍보 채널

- 🎬 유튜브 쇼츠(30초 시연): https://youtube.com/shorts/3XUi8kqBRu4?si=sLLUynKYgE5wrBan
- ✍️ 네이버 블로그(소개 글): https://blog.naver.com/eojinlee-/224506141083
- 📁 홍보 전략·결과 기록: [`docs/promotion/`](docs/promotion/)

> 도움이 되셨다면 ⭐ **Star**로 알려 주세요. 다음 업데이트의 힘이 됩니다.

---

## 🧑‍💻 팀원용 빠른 시작 (For Team Members)

- 깃허브 사용이 처음이신 팀원은 먼저 [GUIDE.md](./GUIDE.md)를 읽어주세요!
- 파일 작성이나 업로드는 웹 브라우저에서 바로 작성하실 수 있습니다.
