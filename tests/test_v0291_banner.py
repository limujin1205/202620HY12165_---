"""v0.29.1 회귀 테스트 — 최종 확인에서 상충 정보를 고치거나 확인 체크하면 상단 배너가 새로고침 없이 바로 사라짐 (이슈 #14).
실행: python tests/test_v0291_banner.py [index.html 경로]"""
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
    pg.goto(URL + "#type"); pg.wait_for_timeout(400); pg.evaluate("localStorage.clear()"); pg.goto(URL + "#type"); pg.wait_for_timeout(400)
    pg.evaluate(f"loadDemo('{demo}')"); pg.wait_for_timeout(300)
    pg.evaluate(f"addCode('{code}')"); pg.fill("#c-biz", pg.evaluate(f"DEMOS['{demo}'].c.biz")); pg.click("#btn-check"); pg.wait_for_timeout(600)
    pg.evaluate("go('write')"); pg.wait_for_timeout(500); pg.evaluate("$('fo-card').open=true")
banner = lambda pg: pg.inner_text("#cf-banner").strip()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
    print("[1] 면적 상충 → 「차이를 부대시설에 더하기」")
    to_write(pg, "soju", "11122")
    check("처음엔 배너 있음", "서로 맞지 않는 정보가" in banner(pg), banner(pg))
    pg.evaluate("foTab(5)"); pg.wait_for_timeout(300)
    pg.click("[data-cfix='area']"); pg.wait_for_timeout(300)
    check("고치면 배너 바로 사라짐", banner(pg) == "", banner(pg))
    check("최종 확인 통과", "검사 통과" in pg.inner_text("#val-box"))
    pg.reload(); pg.wait_for_timeout(600)
    check("새로고침 뒤에도 배너 없음", banner(pg) == "")
    print("[2] 확인 체크로 해소")
    to_write(pg, "soju", "11122")
    pg.evaluate("foTab(5)"); pg.wait_for_timeout(300)
    pg.check("[data-ack='area']"); pg.wait_for_timeout(300)
    check("체크하면 배너 바로 사라짐", banner(pg) == "", banner(pg))
    check("소제목도 '모두 확인'", "모두 확인했어요" in pg.inner_text("#val-box"))
    pg.uncheck("[data-ack='area']"); pg.wait_for_timeout(300)
    check("체크 풀면 배너 다시 나옴", "1개" in banner(pg), banner(pg))
    check("페이지 오류 없음", errs == [], errs)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
