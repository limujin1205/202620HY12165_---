"""v0.29.4 회귀 테스트 — 사업계획서 HWPX의 공장배치도 그림이 잘리지 않는지 확인.
원인: 그림은 1305×1000px인데 서식의 imgDim·imgClip은 예전 그림 크기(44217×33893)로 고정돼 있어서,
한글이 원래 그림(1305×75=97875)의 왼쪽 45%만 잘라서 보여줬어요.
실행: python tests/test_v0294_layout_pic.py [index.html 경로] [jszip.min.js 경로]"""
import sys, pathlib, base64, zipfile, io, re, struct
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "src/prototype/index.html").resolve()
JSZ = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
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
    U = HTML.as_uri()
    pg.goto(U + "#type"); pg.wait_for_timeout(400); pg.evaluate("localStorage.clear()"); pg.goto(U + "#type"); pg.wait_for_timeout(400)
    pg.evaluate("loadDemo('soju')"); pg.wait_for_timeout(300)
    b64 = pg.evaluate("(async()=>{const bl=await buildHwpx('plan');const u=new Uint8Array(await bl.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)})()")
    z = zipfile.ZipFile(io.BytesIO(base64.b64decode(b64)))
    png = z.read("BinData/layout.png"); w, h = struct.unpack(">II", png[16:24])
    pic = re.search(r'<hp:pic [^>]*id="777000777"[\s\S]*?</hp:pic>', z.read("Contents/section0.xml").decode()).group(0)
    dim = re.search(r'<hp:imgDim dimwidth="(\d+)" dimheight="(\d+)"', pic).groups()
    clip = re.search(r'<hp:imgClip left="(\d+)" right="(\d+)" top="(\d+)" bottom="(\d+)"', pic).groups()
    cur = re.search(r'<hp:curSz width="(\d+)" height="(\d+)"', pic).groups()
    print(f"  png {w}x{h}, imgDim {dim}, imgClip {clip}, curSz {cur}")
    check("imgDim = 그림 픽셀 × 75", (int(dim[0]), int(dim[1])) == (w * 75, h * 75))
    check("imgClip이 그림 전체", clip == ("0", str(w * 75), "0", str(h * 75)))
    check("화면 크기 비율 = 그림 비율", abs(int(cur[0]) / int(cur[1]) - w / h) < 0.01)
    b.close()
print(f"\n{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
