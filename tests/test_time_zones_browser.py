"""Chart time strip time zones (like TradingView): row 1 zone, optional row 2 with its own zone, menu on the bottom-right clock.
Real headless Chromium, network blocked, fake candles (MOCK-TESTED ONLY). Run: PYTHONPATH=. python3 tests/test_time_zones_browser.py"""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules.workspace import build_workspace_html  # noqa: E402

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP: playwright not installed (CI installs it from requirements-dev.txt)")
    sys.exit(0)

html = build_workspace_html(["BTC-USDT"], lang="en")
path = os.path.join(tempfile.mkdtemp(), "ws.html")
open(path, "w", encoding="utf-8").write(html)
SHOT = os.environ.get("TZ_SHOT")

CHECK = """() => {
  const out = {}, t = Date.UTC(2026, 6, 15, 14, 30);   // 15 Jul 2026 14:30 UTC (New York on summer time)
  const ny = xtzParts(t, "America/New_York"), ca = xtzParts(t, "Africa/Cairo"), ry = xtzParts(t, "Asia/Riyadh");
  out.ny = ny.h + ":" + ny.m; out.ry = ry.h + ":" + ry.m; out.offNY = xtzOff("America/New_York", t); out.offRY = xtzOff("Asia/Riyadh", t);
  out.offW = xtzOff("America/New_York", Date.UTC(2026, 0, 15, 12)); out.bad = xtzParts(t, "Not/AZone").h === new Date(t).getHours();
  const ch = [...XTZ_CHARTS].find(c => c.cv && c.cv.isConnected && c.W > 200); out.chart = !!ch; if (!ch) return out;
  const d = [], t0 = Date.UTC(2026, 6, 15, 0, 0); for (let i = 0; i < 200; i++){ const o = 100 + Math.sin(i/9)*5; d.push({t:t0 + i*900e3, o, h:o+1, l:o-1, c:o+.3, v:10}); }
  ch.tf = "15m"; ch.data = d; ch.draw();
  XTZ.z1 = "America/New_York"; XTZ.two = false; xtzSave(); out.pb1 = ch.PB; out.lbl1 = ch.fmtTime(t);
  XTZ.two = true; XTZ.z2 = "Africa/Cairo"; xtzSave(); out.pb2 = ch.PB; out.lbl2 = ch.fmtTime(t, false, XTZ.z2);
  out.saved = JSON.stringify(store.get(LS + "_tz", {}));
  window.__ch = ch; return out; }"""

with sync_playwright() as pw:
    # PW_CHROMIUM = path to a Chromium binary when the installed Playwright build has no matching browser (sandbox)
    b = pw.chromium.launch(**({"executable_path": os.environ["PW_CHROMIUM"]} if os.environ.get("PW_CHROMIUM") else {}))
    p = b.new_page(viewport={"width": 1400, "height": 900})
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)[:160]))
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
    p.goto("file://" + path)
    p.wait_for_timeout(2000)
    o = p.evaluate(CHECK)
    menu = None
    if o.get("chart"):
        p.wait_for_timeout(300)
        box = p.evaluate("() => { const r = __ch.cv.getBoundingClientRect(), Z = __ch._tzX; return Z ? {x: r.left + (Z.x + Z.w/2)*__ch.S, y: r.top + (Z.y + Z.h/2)*__ch.S} : null; }")
        if box:
            p.mouse.click(box["x"], box["y"])
            p.wait_for_timeout(200)
            menu = p.evaluate("() => { const m = document.querySelector('.ctxm'); return m ? m.querySelectorAll('select').length : 0; }")
            if SHOT:
                p.screenshot(path=SHOT)
            p.mouse.click(30, 30)
            p.wait_for_timeout(100)
            o["menuClosed"] = p.evaluate("() => !document.querySelector('.ctxm')")
    b.close()

fails = []
def ok(cond, msg):
    if not cond:
        fails.append(msg)

ok(o["ny"] == "10:30", "New York summer time 10:30: %s" % o["ny"])
ok(o["ry"] == "17:30", "Riyadh 17:30: %s" % o["ry"])
ok(o["offNY"] == "UTC-4" and o["offW"] == "UTC-5", "New York DST offsets: %s / %s" % (o["offNY"], o["offW"]))
ok(o["offRY"] == "UTC+3", "Riyadh offset: %s" % o["offRY"])
ok(o["bad"], "unknown zone falls back to local time")
ok(o.get("chart"), "a chart registered in XTZ_CHARTS")
if o.get("chart"):
    ok(o["pb1"] - o["pb2"] == 16, "second row takes 16 px: %s -> %s" % (o["pb1"], o["pb2"]))
    ok(o["lbl1"] == "10:30", "row 1 label in New York time: %s" % o["lbl1"])
    ok(o["lbl2"] in ("16:30", "17:30"), "row 2 label in Cairo time: %s" % o["lbl2"])
    ok('"two":true' in o["saved"], "settings saved: %s" % o["saved"])
    ok(menu == 2, "click on the corner clock opens the menu with 2 zone selects: %s" % menu)
    ok(o.get("menuClosed"), "outside click closes the menu")
ok(not errs, "page errors: %s" % errs)
if fails:
    print("FAIL:\n  " + "\n  ".join(fails))
    sys.exit(1)
print("OK time zones (mock-tested only):", {k: o[k] for k in ("ny", "ry", "offNY", "lbl1", "lbl2")})
