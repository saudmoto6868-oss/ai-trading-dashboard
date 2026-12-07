"""Owner 2026-12-06 Workspace fixes, in a real headless Chromium (lite page + fake Streamlit parent + fake OKX candles; MOCK-TESTED ONLY):
- a page reload keeps each chart's zoom AND visible range, the Elliott boxes closed with ✕, the ▴ fold of all data boxes, and the two time rows;
- the ▴ arrow is always on the chart and folds every chart (one saved switch) without touching each box's own on / off;
- a refresh of chart-only data (taker / ledger / strategy boxes) rebuilds no widget at all;
- the pattern 🔔 sits in the chart toolbar, not over the chart;
- a ⚙ on the time axis opens the time-zone menu (New York + Cairo rows)."""
import functools
import http.server
import json
import os
import shutil
import sys
import tempfile
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import workspace as W  # noqa: E402

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP: playwright not installed (CI installs it from requirements-dev.txt)")
    sys.exit(0)

W._lite_component()
src = os.path.join(tempfile.gettempdir(), "xpix_ws_lite")
index = open(os.path.join(src, "index.html"), encoding="utf-8").read()
js_name = index.split('const JS = "', 1)[1].split('"', 1)[0]
site = tempfile.mkdtemp()
shutil.copy(os.path.join(src, "index.html"), site)
shutil.copy(os.path.join(src, js_name), site)
cfg = W.workspace_cfg(["BTC-USDT"], lang="en")
open(os.path.join(site, "parent.html"), "w").write("""<!doctype html><html><body style="margin:0">
<iframe id="f" src="index.html?blank=1" style="width:1300px;height:900px;border:0"></iframe><script>
window.__stamp = "a"; const f = document.getElementById("f");
window.render = () => f.contentWindow.postMessage({type:"streamlit:render", args:{cfg:window.__cfg, stamp:window.__stamp, height:900}}, "*");
addEventListener("message", ev => { const d = ev.data || {}; if (d.type === "streamlit:componentReady") render(); });
</script></body></html>""")


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=site))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = "http://127.0.0.1:%d/" % srv.server_address[1]


def candles(r):   # fake OKX candles, newest first
    q = r.request.url
    bar = q.split("bar=", 1)[1].split("&", 1)[0] if "bar=" in q else "1H"
    step = {"1m": 60, "5m": 300, "15m": 900, "1H": 3600, "4H": 14400, "1D": 86400}.get(bar, 3600) * 1000
    t = int(time.time() * 1000) // step * step
    n = 0 if "history-candles" in q else int(q.split("limit=", 1)[1].split("&", 1)[0] if "limit=" in q else 100)
    rows = [[str(t - i * step), str(100 + i % 7), str(101 + i % 7), str(99 + i % 7), str(100 + i % 7), "10", "0", "0", "1"] for i in range(n)]
    r.fulfill(status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"}, body=json.dumps({"code": "0", "data": rows}))


with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 1400, "height": 1000})
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)[:160]))
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else candles(r) if "/market/candles" in r.request.url or "/market/history-candles" in r.request.url else r.abort())
    p.add_init_script("window.__cfg = %s;" % json.dumps(cfg))

    def fr():
        return next(f for f in p.frames if "index.html" in f.url)

    def charts_ready():
        for _ in range(200):
            try:
                if fr().evaluate("typeof Ws === 'object' && Ws.panels.filter(q => q.type === 'chart').length > 0 && Ws.panels.filter(q => q.type === 'chart').every(q => q.chart.data.length > 100)"):
                    return
            except Exception:
                pass
            p.wait_for_timeout(100)
        raise AssertionError("charts did not load")

    p.goto(base + "parent.html")
    for _ in range(150):
        try:
            if fr().evaluate("typeof Ws === 'object'"):
                break
        except Exception:
            pass
        p.wait_for_timeout(100)
    fr().evaluate("() => { Ws.build(Ws.defaults()); Ws.save(); }")
    charts_ready()
    p.wait_for_timeout(800)

    # --- set: zoom + scroll back on the first chart, close the Elliott scenarios box, fold all boxes, two time rows NY + Cairo (through the ⚙)
    first = "Ws.panels.find(q => q.type === 'chart')"
    fr().evaluate("() => { const ch = %s.chart; ch.bw = 23; ch.r = ch.data.length - 1 - 60; ch.clampR(); ch.draw(); ch.saveView(); }" % first)
    view0 = fr().evaluate("() => { const ch = %s.chart; return [ch.bw, ch.data.length - 1 - ch.r]; }" % first)
    fr().evaluate("() => { CandleChart.scenOn = false; }")
    assert fr().evaluate("%s.chart._gChip !== null" % first), "the fold arrow is always on the chart"
    ll0 = fr().evaluate("%s.chart.llTbl" % first)
    fr().evaluate("() => { const ch = %s.chart; ch.rsiOn = true; ch.draw(); }" % first)
    assert fr().evaluate("%s.chart.subActive().includes('rsi')" % first)
    fr().evaluate("() => { %s.chart.infoOpen = false; }" % first)
    assert fr().evaluate("() => { const ch = %s.chart; return ch.subActive().length === 0 && ch.subH === 0 && ch.rsiOn === true; }" % first), "the fold also folds the indicator panes, keeping their switches"
    assert fr().evaluate("Ws.panels.filter(q => q.type === 'chart').every(q => q.chart.infoOpen === false)"), "one arrow folds every chart"
    assert fr().evaluate("%s.chart.llTbl" % first) == ll0, "folding must not change a box's own switch"
    # the gear: click it on the canvas -> the time-zone menu -> quick pair New York / Cairo
    fr().evaluate("%s.chart.draw()" % first)
    g = fr().evaluate("() => { const ch = %s.chart, G = ch._tzG, r = ch.cv.getBoundingClientRect(); return G && {x: r.left + (G.x + G.w/2)*ch.S, y: r.top + (G.y + G.h/2)*ch.S}; }" % first)
    assert g, "gear drawn on the time axis"
    box = p.locator("#f").bounding_box()
    p.mouse.click(box["x"] + g["x"], box["y"] + g["y"])
    p.wait_for_timeout(300)
    assert fr().evaluate("!!document.querySelector('.ctxm')"), "the gear opens the time-zone menu"
    fr().evaluate("() => [...document.querySelectorAll('.ctxm button')].find(x => /New York/.test(x.textContent) && /Cairo/.test(x.textContent)).click()")
    # --- the pattern bell lives in the chart toolbar
    fr().evaluate("() => { const ch = %s.chart; ch.palertOn = true; ch.patTick(); }" % first)
    assert fr().evaluate("() => { const bx = %s.chart._paBox; return !!bx && bx.parentElement.classList.contains('tb') && bx.classList.contains('intb'); }" % first), "bell in the toolbar"

    # --- a chart-only data refresh rebuilds nothing; a news refresh rebuilds the other widgets only
    fr().evaluate("() => Ws.panels.forEach(q => { q.__keep = 1; })")
    n_all = fr().evaluate("Ws.panels.length")
    p.evaluate("() => { window.__cfg = Object.assign({}, window.__cfg, {taker: {'BTC|CONTRACTS': {}}, ledger: {bpr: {n: 2}}}); window.__stamp = 'b'; render(); }")
    p.wait_for_timeout(800)
    kept_quiet = fr().evaluate("Ws.panels.filter(q => q.__keep).length")
    assert kept_quiet == n_all, ("chart-only data must rebuild no widget", kept_quiet, n_all)
    mx_type = fr().evaluate("() => { const q = Ws.panels.find(x => x.type !== 'chart'); q.toggleMax(); return q.type; }")   # maximized widget (taken from PR #348)
    p.evaluate("() => { window.__cfg = Object.assign({}, window.__cfg, {news: [{headline: 'N1', source: 'x', url: '', summary: '', datetime: ''}]}); window.__stamp = 'c'; render(); }")
    p.wait_for_timeout(800)
    kept_news = fr().evaluate("Ws.panels.filter(q => q.__keep).length")
    n_ch = fr().evaluate("Ws.panels.filter(q => q.type === 'chart').length")
    assert n_ch <= kept_news < n_all, (kept_news, n_ch, n_all)
    assert fr().evaluate("Ws.panels.find(x => x.type === %s).max === true" % json.dumps(mx_type)), "a maximized widget stays maximized after a refresh"

    # --- reload the page (= a Streamlit refresh that reloads the frame): everything comes back as it was
    uid = fr().evaluate("%s.state.chartUid" % first)
    p.reload()
    charts_ready()
    p.wait_for_timeout(800)
    same = "Ws.panels.find(q => q.state.chartUid === %s)" % json.dumps(uid)
    assert fr().evaluate("!!" + same), "layout restored"
    view1 = fr().evaluate("() => { const ch = %s.chart; return [ch.bw, ch.data.length - 1 - ch.r]; }" % same)
    assert abs(view1[0] - view0[0]) < 0.01 and abs(view1[1] - view0[1]) <= 1, ("zoom + visible range kept", view0, view1)
    assert fr().evaluate("Ws.panels.filter(x => x.max).length === 1 && Ws.panels.find(x => x.type === %s).max === true" % json.dumps(mx_type)), "maximized again after a reload"
    assert fr().evaluate("CandleChart.scenOn === false && CandleChart.mtfOn === true"), "the closed Elliott box stays closed, the others stay open"
    assert fr().evaluate("Ws.panels.filter(q => q.type === 'chart').every(q => q.chart.infoOpen === false)"), "fold kept"
    assert fr().evaluate("XTZ.two === true && XTZ.z1 === 'America/New_York' && XTZ.z2 === 'Africa/Cairo' && %s.chart.tsH === 36" % same), "two time rows kept"
    assert not errs, errs
    b.close()
srv.shutdown()
print("ok ws stable ui: zoom %s kept as %s after reload, boxes / fold / time rows kept, quiet refresh kept %d/%d widgets, news refresh kept %d (charts %d), bell in toolbar, gear opens the menu" % (view0, view1, kept_quiet, n_all, kept_news, n_ch))
