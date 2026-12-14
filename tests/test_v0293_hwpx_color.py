"""v0.29.3 회귀 테스트 — HWPX 서식에 들어가는 회사명·대표자 등 입력값이 검정 글씨인지 확인.
(사업계획서 표지 회사명이 파란색, 신청서 서명란 회사명이 회색으로 나오던 문제)
실행: python tests/test_v0293_hwpx_color.py [index.html 경로] [jszip.min.js 경로]"""
import sys, pathlib, base64, zipfile, io, re
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "src/prototype/index.html").resolve()
JSZ = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
URL = HTML.as_uri()
ok = fail = 0
def check(name, cond, extra=""):
    global ok, fail
    if cond: ok += 1; print("  PASS", name)
    else: fail += 1; print("  FAIL", name, extra)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    def rt(r):
        u = r.request.url
        if "jszip" in u and JSZ: r.fulfill(body=JSZ.read_text(), content_type="application/javascript")
        elif u.startswith("file:") or "jszip" in u: r.continue_()
        else: r.abort()
    pg.route("**/*", rt)
    pg.goto(URL + "#type"); pg.wait_for_timeout(400); pg.evaluate("localStorage.clear()"); pg.goto(URL + "#type"); pg.wait_for_timeout(400)
    pg.evaluate("loadDemo('soju')"); pg.wait_for_timeout(300)
    for kind in ["plan", "app"]:
        b64 = pg.evaluate(f"(async()=>{{const bl=await buildHwpx('{kind}');const u=new Uint8Array(await bl.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}})()")
        z = zipfile.ZipFile(io.BytesIO(base64.b64decode(b64)))
        h = z.read("Contents/header.xml").decode()
        col = {m.group(1): m.group(2).upper() for m in re.finditer(r'<hh:charPr id="(\d+)"[^>]*textColor="([^"]+)"', h)}
        runs = [(m.group(1), m.group(2)) for n in z.namelist() if n.startswith("Contents/section") for m in re.finditer(r'<hp:run charPrIDRef="(\d+)"><hp:t>([^<]*)', z.read(n).decode())]
        hits = [(c, t) for c, t in runs if "한양증류소" in t]
        check(f"{kind}: 회사명이 들어간 칸 있음", len(hits) >= 2, hits)
        bad = [(c, col.get(c), t[:30]) for c, t in hits if col.get(c) != "#000000"]
        check(f"{kind}: 회사명은 모두 검정 글씨", not bad, bad)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
