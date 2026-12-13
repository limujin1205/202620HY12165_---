"""산단EASY v0.29 회귀 테스트 — 현직자 피드백 5건.
1) 시·도 없이 시·군·구만 써도 주소 인식  2) 챗봇 표시(누르기 전)  3) 생산공정도 칸 입력
4) 일상어로도 업종 추천  5) 업종 이름이 생산품에 자동으로 들어가지 않음
실행: python tests/test_v029_feedback.py [index.html 경로]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1] / "src/prototype/index.html").resolve()
URL = HTML.as_uri()
ok = fail = 0
def check(name, cond, extra=""):
    global ok, fail
    if cond: ok += 1; print("  PASS", name)
    else: fail += 1; print("  FAIL", name, extra)

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
    pg.goto(URL + "#type"); pg.wait_for_timeout(400); pg.evaluate("localStorage.clear()"); pg.goto(URL + "#type"); pg.wait_for_timeout(400)

    print("[1] 주소 — 시·도 없이")
    A = lambda a: pg.evaluate(f"parseAddr({a!r})")
    r = A("부평구 부평대로 168"); check("부평구 → 인천광역시", r["ok"] and r["full"].startswith("인천광역시 부평구"), r)
    r = A("단원구 원시동"); check("단원구 → 경기도 안산시", r["ok"] and r["full"].startswith("경기도 안산시 단원구"), r)
    r = A("화성 동탄대로 1"); check("화성 → 경기도 화성시", r["ok"] and r["full"].startswith("경기도 화성시"), r)
    r = A("서구 청라동 1"); check("서구 → 후보 고르기", (not r["ok"]) and len(r.get("cands") or []) >= 4, r)
    r = A("고성군 거진읍"); check("고성군 → 강원·경남 후보", sorted(c["sidoS"] for c in r.get("cands") or []) == ["강원", "경남"], r)
    r = A("중구 을지로 1"); check("중구 → 서울 + 다른 곳 후보", r["ok"] and r["seoul"] and len(r.get("alts") or []) >= 3, r)
    r = A("구로구 디지털로 300"); check("서울 구는 그대로", r["ok"] and r["seoul"], r)
    r = A("경기도 시흥시 정왕동"); check("시·도부터 쓴 주소 그대로", r["ok"] and r["sido"] == "경기도", r)
    pg.evaluate("loadDemo('soju')"); pg.wait_for_timeout(300); pg.evaluate("go('place')"); pg.wait_for_timeout(300)
    pg.fill("#p-addr", "서구 청라동 1"); pg.wait_for_timeout(300)
    chips = pg.locator("[data-sidofix]")
    check("후보 칩 표시", chips.count() >= 4)
    pg.locator("[data-sidofix]", has_text="인천").first.click(); pg.wait_for_timeout(300)
    check("칩 누르면 시·도 붙음", pg.input_value("#p-addr").startswith("인천광역시 서구 청라동"), pg.input_value("#p-addr"))

    print("[2] 챗봇 표시")
    check("데스크톱: 'AI 챗봇' 글씨", pg.locator("#chat-fab small").is_visible() and "챗봇" in pg.inner_text("#chat-fab"))
    m = b.new_page(viewport={"width": 390, "height": 800}); m.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
    m.goto(URL + "#type"); m.wait_for_timeout(400)
    check("모바일: 'AI 챗봇' 글씨 보임", m.locator("#chat-fab small").is_visible())
    m.close()

    print("[4] 일상어 업종 추천")
    R = lambda t: pg.evaluate(f"recommendCodes({t!r},3).map(x=>x.code)")
    for t, c in [("장난감인형만든다", "33401"), ("봉제인형 제작", "33401"), ("마스크팩 생산", "20423"), ("빵 굽는 공장", "10602"), ("옷 만드는 공장", "14199"), ("수제맥주 양조", "11112"), ("드론 조립", "31312")]:
        r = R(t); check(f"'{t}' → {c} 1순위", r[:1] == [c], r)

    print("[5] 업종 이름 ≠ 생산품 / [3] 공정 칸")
    pg.evaluate("localStorage.clear()"); pg.goto(URL + "#type"); pg.wait_for_timeout(400)
    pg.evaluate("loadDemo('soju')"); pg.wait_for_timeout(300)
    pg.evaluate("$('x-product').value=''; save()")
    pg.evaluate("addCode('11122')"); pg.fill("#c-biz", pg.evaluate("DEMOS['soju'].c.biz")); pg.click("#btn-check"); pg.wait_for_timeout(600)
    pg.evaluate("go('write')"); pg.wait_for_timeout(500); pg.evaluate("$('fo-card').open=true")
    check("생산품이 업종 이름으로 안 채워짐", pg.input_value("#x-product") == "", pg.input_value("#x-product"))
    pg.evaluate("goField('x-product')"); pg.wait_for_timeout(400)
    pg.fill("#x-product", "소주 제조업"); pg.locator("#x-product").blur(); pg.wait_for_timeout(200)
    msg = pg.evaluate("fieldMsg('x-product')")
    check("업종 이름 넣으면 확인 안내", msg and msg["lv"] == "warn", msg)
    pg.fill("#x-product", "증류식 소주"); pg.wait_for_timeout(200)
    check("제품 이름이면 안내 없음", pg.evaluate("fieldMsg('x-product')") is None)
    pg.evaluate("goField('fo-process')"); pg.wait_for_timeout(400)
    n0 = pg.locator("[data-proc]").count()
    want = len([x for x in pg.evaluate("FOSAVED['fo-process']").split("\n") if x.strip()])
    check("공정 칸 표시(예시 단계 수만큼)", n0 == want and n0 >= 3, (n0, want))
    check("원래 줄글 칸은 숨김", not pg.locator("#fo-process").is_visible() or pg.evaluate("$('fo-process').classList.contains('proc-src')"))
    pg.click("[data-procadd]"); pg.wait_for_timeout(100)
    pg.locator("[data-proc]").nth(n0).fill("출하"); pg.wait_for_timeout(100)
    check("공정 추가 → 값 저장", pg.evaluate("FOSAVED['fo-process']").split("\n")[-1] == "출하", pg.evaluate("FOSAVED['fo-process']"))
    pg.click("[data-procx='0']"); pg.wait_for_timeout(100)
    v = pg.evaluate("FOSAVED['fo-process']").split("\n")
    check("공정 지우기", len(v) == n0 and v[-1] == "출하", v)
    pg.evaluate("collectFO(); renderFOForm()"); pg.wait_for_timeout(200)
    check("다시 그려도 유지", pg.locator("[data-proc]").count() == n0)
    check("페이지 오류 없음", errs == [], errs)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
