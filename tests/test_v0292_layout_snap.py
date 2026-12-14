"""v0.29.2 회귀 테스트 — 새로 추가한 생산설비(연속식 증류기)를 기존 설비(발효조·상압 증류기)와 같은 줄에 맞춰 놓을 수 있음.
원인: 자동 배치는 0.25m 칸, 끌어 옮기기는 0.5m 칸이라 서로 줄이 안 맞았어요.
실행: python tests/test_v0292_layout_snap.py [index.html 경로]"""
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
    pg.evaluate("loadDemo('soju')"); pg.wait_for_timeout(300)
    pg.evaluate("addCode('11122')"); pg.fill("#c-biz", pg.evaluate("DEMOS['soju'].c.biz")); pg.click("#btn-check"); pg.wait_for_timeout(600)
    pg.evaluate("go('layout')"); pg.wait_for_timeout(600)
    pg.evaluate("PF.push({name:'연속식 증류기',cap:'300L',qty:'2대',note:'',em:'배출 없음'});pfSync();syncEquip();renderLayout()")
    idx = lambda n: pg.evaluate(f"LY.boxes.findIndex(b=>b.name==={n!r})")
    box = lambda i: pg.evaluate(f"[LY.boxes[{i}].x,LY.boxes[{i}].y]")
    k = pg.evaluate("lyScale()")
    def drag_to(i, tx, ty):
        el = pg.locator(f"[data-i='{i}']").first; el.scroll_into_view_if_needed(); bb = el.bounding_box()
        ratio = pg.locator("#ly-svg").bounding_box()["width"] / pg.evaluate("$('ly-svg').viewBox.baseVal.width")
        x0, y0 = box(i); sx, sy = bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
        dx, dy = (tx - x0) * k * ratio, (ty - y0) * k * ratio
        pg.mouse.move(sx, sy); pg.mouse.down(); pg.mouse.move(sx + dx / 2, sy + dy / 2, steps=4); pg.mouse.move(sx + dx, sy + dy, steps=4)
        g = pg.locator(".ly-guide").count(); pg.mouse.up(); pg.wait_for_timeout(150); return g
    c2 = idx("연속식 증류기 2"); ref = box(idx("상압 증류기 1"))
    check("상압 증류기는 0.25m 칸에 놓임", ref[1] % 0.5 == 0.25, ref)
    g = drag_to(c2, 13.0, ref[1] + 0.08)   # 줄에서 8cm 어긋나게 놓아도
    x, y = box(c2)
    check("기존 설비와 같은 줄로 딱 붙음", y == ref[1], (x, y, ref))
    check("끄는 동안 정렬선 표시", g >= 1, g)
    check("놓으면 정렬선 사라짐", pg.locator(".ly-guide").count() == 0)
    g = drag_to(c2, 12.9, 6.6)              # 주변에 붙을 곳 없음 → 0.25m 칸
    x, y = box(c2)
    check("설비는 0.25m 단위로 움직임", (x * 4) % 1 == 0 and (y * 4) % 1 == 0, (x, y))
    room = idx("발효실"); r0 = box(room)
    drag_to(room, r0[0] + 0.3, r0[1]) if not pg.evaluate(f"LY.boxes[{room}].lock") else None
    r1 = box(room)
    check("공간(방)은 0.5m 단위 유지", (r1[0] * 2) % 1 == 0 and (r1[1] * 2) % 1 == 0, r1)
    check("페이지 오류 없음", errs == [], errs)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
