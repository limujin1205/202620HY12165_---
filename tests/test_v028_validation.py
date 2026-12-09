"""산단EASY v0.28 회귀 테스트 — 입력 검증·출력 잠금·상충 정보·면적·배치도 저장·소수점.
실행: pip install playwright && playwright install chromium
      python tests/test_v028_validation.py [index.html 경로]
외부 CDN(JSZip·pdf.js)은 막고 돌려요. HWPX 생성 자체는 검사하지 않고 '잠금' 여부만 봐요."""
import sys, pathlib
from playwright.sync_api import sync_playwright
HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1] / "src/prototype/index.html").resolve()
URL = HTML.as_uri()
ok = fail = 0
def check(name, cond, extra=""):
    global ok, fail
    if cond: ok += 1; print("  PASS", name)
    else: fail += 1; print("  FAIL", name, extra)

def to_write(pg, demo, code):
    pg.goto(URL + "#type"); pg.wait_for_timeout(500)
    pg.evaluate("localStorage.clear()"); pg.goto(URL + "#type"); pg.wait_for_timeout(500)
    pg.evaluate(f"loadDemo('{demo}')"); pg.wait_for_timeout(300)
    pg.evaluate(f"addCode('{code}')"); pg.fill("#c-biz", pg.evaluate(f"DEMOS['{demo}'].c.biz")); pg.click("#btn-check"); pg.wait_for_timeout(600)
    pg.evaluate("go('write')"); pg.wait_for_timeout(500)
    pg.evaluate("$('fo-card').open=true")

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
    hw_calls = []
    print("[1] 비제조업 예시(SW) — 정상 데이터는 통과")
    to_write(pg, "sw", "58222")
    v = pg.evaluate("validateAll().filter(x=>x.lv==='err').map(x=>x.label+': '+x.msg)")
    cf = pg.evaluate("conflicts().map(c=>c.key)")
    check("오류 없음", v == [], v); check("상충 없음", cf == [], cf)
    check("탭 5개", pg.locator("#fo-tabs button").count() == 5)
    check("출력 게이트 통과", pg.evaluate("gateOK()") is True)

    print("[2] 잘못된 형식은 막힘")
    pg.evaluate("foTab(1)")
    pg.fill("#fo-app_tel", "12ab"); pg.fill("#fo-app_email", "abc@"); pg.locator("#fo-app_email").blur()
    pg.evaluate("collectFO()")
    v = pg.evaluate("validateAll().filter(x=>x.lv==='err').map(x=>x.id)")
    check("전화 오류 감지", "fo-app_tel" in v, v); check("이메일 오류 감지", "fo-app_email" in v, v)
    check("칸 아래 오류 문구", pg.locator('.verr[data-for="fo-app_email"]').count() == 1)
    check("aria-invalid", pg.get_attribute("#fo-app_email", "aria-invalid") == "true")
    check("게이트 차단", pg.evaluate("gateOK()") is False)
    check("최종 확인 탭으로 이동", pg.evaluate("FOTAB") == 5)
    pg.evaluate("$('acc-draft').open=true"); pg.fill("#f-brn", "123-45-6789")
    check("사업자번호 9자리 오류", any(x["id"] == "f-brn" and x["lv"] == "err" for x in pg.evaluate("validateAll()")))
    pg.fill("#f-brn", "000-00-00000")
    for tel in ["0507-1234-5678", "1588-1234", "031-123-4567"]:
        pg.evaluate("foTab(1)"); pg.fill("#fo-app_tel", tel); pg.evaluate("collectFO()")
        check(f"전화 {tel} 허용", not any(x["id"] == "fo-app_tel" for x in pg.evaluate("validateAll()")))
    pg.evaluate("foTab(1)"); pg.fill("#fo-app_tel", "02-123-4567"); pg.fill("#fo-app_email", "help@example.com"); pg.evaluate("collectFO()")

    print("[3] 필수값(용도지역) 비우면 막힘 · 지목은 법정 목록")
    pg.evaluate("foTab(2)"); pg.select_option("#fo-zoning", ""); pg.evaluate("collectFO()")
    check("용도지역 필수 차단", any(x["id"] == "fo-zoning" for x in pg.evaluate("validateAll().filter(x=>x.lv==='err')")))
    opts = pg.evaluate("[...$('fo-jimok').options].map(o=>o.value).filter(Boolean)")
    check("지목 28개 + 확인 필요", len(opts) == 29, len(opts))
    pg.select_option("#fo-zoning", "확인 필요"); pg.evaluate("collectFO()")
    vv = pg.evaluate("validateAll()")
    check("'확인 필요'는 경고만", any(x["id"] == "fo-zoning" and x["lv"] == "warn" for x in vv) and not any(x["id"] == "fo-zoning" and x["lv"] == "err" for x in vv))
    check("HWPX에는 빈칸", pg.evaluate("hwpxVals().p_zoning") == "")
    pg.select_option("#fo-zoning", "준공업지역"); pg.evaluate("collectFO()")

    print("[4] 사업 유형 ↔ 업종코드 충돌")
    pg.evaluate("S.btype='비제조업';S.codes=['11122'];save()")
    cf = pg.evaluate("conflicts().map(c=>c.key)"); check("유형 충돌 감지", "type" in cf, cf)
    check("게이트 차단", pg.evaluate("gateOK()") is False)
    pg.evaluate("renderVal()"); pg.check('[data-ack="type"]')
    check("확인 체크하면 해제", pg.evaluate("conflicts().filter(c=>!acked(c)).length") == 0)
    pg.evaluate("S.btype='비제조업';S.codes=['58222'];save()")

    print("[5] 입지 충돌 (목록은 개별, 선택은 산단 안)")
    cid = pg.evaluate("CENTERS.find(c=>!c.inComplex).id")
    pg.evaluate(f"S.place.centerId={cid};S.place.cx='in';S.place.complex='sdic';refreshCenter();save()")
    check("입지 충돌 감지", "place" in pg.evaluate("conflicts().map(c=>c.key)"))
    pg.evaluate("go('place')"); pg.wait_for_timeout(300)
    check("2단계에 경고 표시", pg.is_visible("#cx-warn"))

    print("[6] 면적 합계 (소주 예시: 전체 200 ≠ 114+62)")
    to_write(pg, "soju", "11122")
    cf = pg.evaluate("conflicts()"); a = [c for c in cf if c["key"] == "area"]
    check("면적 차이 감지", len(a) == 1, cf)
    pg.evaluate("foTab(5)"); pg.click('[data-cfix="area"]'); pg.wait_for_timeout(200)
    check("부대시설에 차이 더하기 → 해소", not any(c["key"] == "area" for c in pg.evaluate("conflicts()")), pg.evaluate("$('x-subarea').value"))
    check("건축면적 = 세부 합계", pg.evaluate("offData().bldg") == "200", pg.evaluate("offData().bldg"))

    print("[7] 배치도 저장·복원 + 소수점")
    pg.evaluate("go('layout')"); pg.wait_for_timeout(400)
    pg.evaluate("LY.boxes[0].w=10.99489742783178;lySave();renderLayout()")
    n_box = pg.evaluate("LY.boxes.length"); n_door = pg.evaluate("LY.doors.length")
    pg.reload(); pg.wait_for_timeout(600); pg.evaluate("go('layout')"); pg.wait_for_timeout(400)
    check("새로고침 뒤 박스 복원", pg.evaluate("LY.boxes.length") == n_box)
    check("새로고침 뒤 출입문 복원", pg.evaluate("LY.doors.length") == n_door and n_door > 0)
    check("치수 2자리 반올림", pg.evaluate("LY.boxes[0].w") == 10.99)
    check("긴 소수 미표시", "10.99489" not in pg.inner_text("#ly-stage"))
    pg.evaluate("go('layout')"); pg.wait_for_timeout(300); pg.click("#ly-lock-all"); pg.wait_for_timeout(150)
    check("공간 모두 고정", pg.evaluate("LY.boxes.filter(b=>b.cat!=='eq').every(b=>b.lock)"))
    check("고정 표시 🔒", pg.locator("#ly-svg [data-lock]").count() == pg.evaluate("LY.boxes.filter(b=>b.lock).length"))
    check("고정된 박스는 크기 조절 손잡이 없음", pg.evaluate("LY.boxes.every((b,i)=>!b.lock||!document.querySelector(`#ly-svg [data-rs=\"${i}\"]`))"))
    nroom = pg.evaluate("LY.boxes.filter(b=>b.cat!=='eq').length"); pg.click("#ly-clear-eq"); pg.wait_for_timeout(150)
    check("설비만 지우기: 설비 0개·공간 그대로", pg.evaluate("LY.boxes.filter(b=>b.cat==='eq').length") == 0 and pg.evaluate("LY.boxes.length") == nroom)
    pg.click(".toast-undo"); pg.wait_for_timeout(150)
    check("설비만 지우기 되돌리기", pg.evaluate("LY.boxes.filter(b=>b.cat==='eq').length") > 0)
    pg.click('#ly-tools [data-box="창고"]'); pg.wait_for_timeout(150)
    pg.click("#ly-name"); pg.keyboard.press("Control+A"); pg.keyboard.type("제"); pg.keyboard.press("Backspace"); pg.wait_for_timeout(150)
    check("박스 이름 마지막 글자까지 지워짐", pg.input_value("#ly-name") == "" and pg.evaluate("LY.boxes[LY.sel].name") == "")
    check("빈 이름 안내 표시", pg.is_visible("#ly-name-hint"))
    check("이름 없는 박스는 서식 출력 전 오류", any("박스 이름" in x["label"] for x in pg.evaluate("validateAll().filter(x=>x.lv==='err')")))
    pg.keyboard.type("원료 창고 2"); pg.wait_for_timeout(100)
    check("수량 숫자·단위 분리 (4기 → 4 | 기)", pg.evaluate("[...document.querySelectorAll('.pf-row')].some(r=>r.querySelector('[data-k=qtyn]').value==='4'&&r.querySelector('[data-k=qtyu]').value==='기')"))
    pg.click("#pf-add"); row = pg.locator(".pf-row").last
    row.locator('[data-k="name"]').fill("연속식 증류기"); row.locator('[data-k="cap"]').fill("200"); row.locator('[data-k="qtyn"]').fill("2"); pg.wait_for_timeout(120)
    check("용량 숫자만 → 단위 버튼 표시", row.locator('.unit-chips[data-uk="cap"]').is_visible())
    check("단위 없음 확인 권장", any(x["label"] == "생산시설 단위" for x in pg.evaluate("validateAll()")))
    row.locator('[data-unit="L"]').click(); pg.wait_for_timeout(100)
    check("단위 버튼 → 200L · 수량 2대", pg.evaluate("PF[PF.length-1].cap") == "200L" and pg.evaluate("PF[PF.length-1].qty") == "2대")
    check("주요 설비 자동 채움", "연속식 증류기 2대" in pg.evaluate("$('f-equip').value"))
    pg.evaluate("LY.doors=[];lySave()")
    check("출입문 없으면 오류", any("출입문" in x["label"] for x in pg.evaluate("validateAll().filter(x=>x.lv==='err')")))

    check("페이지 오류 없음", not errs, errs)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
