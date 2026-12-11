"""Speed (owner 2026-12-11 "slow, keeps updating, hangs"): on the lite Workspace the 2.3 MB strategy-box table no longer rides on
every Streamlit rerun. (1) _lite_offload moves it to a file next to the app script and leaves only its name in the page data.
(2) In a real headless Chromium, the page fetches that file only when a chart turns the boxes on, exactly once, and draws them.
MOCK-TESTED ONLY (local server, fake candles). Run: python3 tests/test_ws_lite_strat_fetch.py"""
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

# (1) offload: big table out, file name in
table = {"BTC-USDT|1H": {"symbol": "BTC-USDT", "tf": "1H", "k": ["a"], "c": ["#4da3ff"], "m": [[0, 1, 1, 2, 100, 98, 103, 1.5]] * 2000}}
doc = W._lite_offload({"strat": table, "lang": "en"})
assert doc["strat"] is None and doc["stratUrl"].startswith("strat.") and doc["stratUrl"].endswith(".json"), doc.get("stratUrl")
fpath = W._lite_dir() / doc["stratUrl"]
assert json.loads(fpath.read_text(encoding="utf-8")) == table
assert len(json.dumps(doc)) < 500, "the rerun payload keeps only the file name"
assert W._lite_offload({"strat": {}, "lang": "en"}) == {"strat": {}, "lang": "en"}, "nothing to move -> same doc"
assert W._lite_offload(doc) == doc, "already moved -> same doc"
print("ok offload")

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP browser part: playwright not installed")
    sys.exit(0)

# (2) browser: lazy, once, drawn
src = str(W._lite_dir())
index = open(os.path.join(src, "index.html"), encoding="utf-8").read()
js_name = index.split('const JS = "', 1)[1].split('"', 1)[0]
site = tempfile.mkdtemp()
shutil.copy(os.path.join(src, "index.html"), site)
shutil.copy(os.path.join(src, js_name), site)
cfg = W.workspace_cfg(["BTC-USDT"], lang="en")
cfg["strat"], cfg["stratUrl"] = None, "strat.test.json"
open(os.path.join(site, "parent.html"), "w").write("""<!doctype html><html><body style="margin:0">
<iframe id="f" src="index.html" style="width:1300px;height:700px;border:0"></iframe><script>
const f = document.getElementById("f");
addEventListener("message", ev => { const d = ev.data || {}; if (d.type === "streamlit:componentReady")
  f.contentWindow.postMessage({type:"streamlit:render", args:{cfg:window.__cfg, stamp:"a", height:700}}, "*"); });
</script></body></html>""")
hits = []


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *a):
        hits.append(self.path)


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=site))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = "http://127.0.0.1:%d/" % srv.server_address[1]
n_strat = lambda: sum(1 for h in hits if "strat.test.json" in h)  # noqa: E731


def candles(r):
    q = r.request.url
    bar = q.split("bar=", 1)[1].split("&", 1)[0] if "bar=" in q else "1H"
    step = {"1m": 60, "5m": 300, "15m": 900, "1H": 3600, "4H": 14400, "1D": 86400}.get(bar, 3600) * 1000
    t = int(time.time() * 1000) // step * step
    n = 0 if "history-candles" in q else 300
    rows = [[str(t - i * step), str(100 + i % 7), str(101 + i % 7), str(99 + i % 7), str(100 + i % 7), "10", "0", "0", "1"] for i in range(n)]
    r.fulfill(status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"}, body=json.dumps({"code": "0", "data": rows}))


with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 1400, "height": 900})
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)[:160]))
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else candles(r) if "candles" in r.request.url else r.abort())
    p.add_init_script("window.__cfg = %s;" % json.dumps(cfg))
    p.goto(base + "parent.html")
    fr = None
    for _ in range(60):
        fr = next((f for f in p.frames if "index.html" in f.url), None)
        if fr and fr.evaluate("() => typeof Ws !== 'undefined' && Ws.panels.some(q => q.type === 'chart' && q.chart.data.length > 50)"):
            break
        p.wait_for_timeout(250)
    info = fr.evaluate("""() => { const ch = Ws.panels.find(q => q.type === 'chart').chart, D = ch.data, n = D.length;
      return {sym: ch.sym, tf: ch.tf, t: [D[n-8].t, D[n-6].t, D[n-4].t], c: D[n-8].c}; }""")
    m = lambda t, side: [0, side, t, t, info["c"], info["c"] - 2 * side, info["c"] + 3 * side, 1.5]  # noqa: E731
    payload = {info["sym"] + "|" + info["tf"]: {"symbol": info["sym"], "tf": info["tf"], "k": ["mock_a"], "c": ["#4da3ff"],
                                                 "m": [m(info["t"][0], 1), m(info["t"][1], -1), m(info["t"][2], 1)]}}
    open(os.path.join(site, "strat.test.json"), "w").write(json.dumps(payload))
    p.wait_for_timeout(800)
    off = n_strat()
    fr.evaluate("() => { const ch = Ws.panels.find(q => q.type === 'chart').chart; ch.stratOn = true; ch.draw(); }")
    for _ in range(40):
        p.wait_for_timeout(150)
        lbl = fr.evaluate("() => (Ws.panels.find(q => q.type === 'chart').chart._strLbl || []).length")
        if lbl:
            break
    fr.evaluate("() => { const ch = Ws.panels.find(q => q.type === 'chart').chart; ch.draw(); ch.draw(); }")
    p.wait_for_timeout(300)
    b.close()
srv.shutdown()
assert off == 0, "boxes off -> the table is not fetched (%d)" % off
assert n_strat() == 1, "fetched exactly once (%d)" % n_strat()
assert lbl >= 1, "boxes drawn from the fetched table"
assert not errs, errs
print("ok lite strategy boxes: no fetch while off, one fetch when on, %d label(s) drawn (mock-tested only)" % lbl)
