# HWPX 서식 템플릿

산단EASY가 결과 서류를 만들 때 쓰는 한글(HWPX) 템플릿이에요. `src/prototype/index.html` 안에 base64로 들어가 있어요.

| 파일 | 원본 | 내용 |
|---|---|---|
| `tpl_app.hwpx` | 2. 산업단지입주계약 신청서·개인정보동의서 (작성예시).hwp | 별지 제25호 신청(확인)서 앞·뒤쪽 + 개인정보 동의서 |
| `tpl_plan.hwpx` | 3-1. 제조업 사업계획서 및 작성예시.hwp | 별지 제2호의2 사업계획서 제1~5쪽 |

## 만드는 방법
1. 원본 HWP → HWPX 변환: [hwp2hwpx](https://github.com/neolord0/hwp2hwpx) (hwplib·hwpxlib)
2. `build_tpl.py`: 작성예시 페이지 삭제, 빈칸에 `{{키}}` 자리표시 삽입, 공장배치도 그림 자리 추가
3. 페이지에서 JSZip으로 `{{키}}`를 입력값으로 바꿔 다운로드 (서버 전송 없음)

원본 서식이 바뀌면 1~2를 다시 하고 index.html의 `HWPX_APP`, `HWPX_PLAN`을 새 base64로 바꾸면 돼요.
