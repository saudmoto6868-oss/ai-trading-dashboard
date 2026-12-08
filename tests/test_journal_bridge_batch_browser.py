"""Live audit 2026-12-07 row 1 (rerun storm), in a real headless Chromium with a fake clock (MOCK-TESTED ONLY):
every `streamlit:setComponentValue` from the hidden journal bridge reruns the whole app, so the bridge must stay quiet.
- 40 ticks inside ONE forming candle, each moving the order-flow mark (modules/ws/22p_ledger_of.js -> 21f Ledger -> bridge): 0 values;
- the candle closes: its mark goes out once, in one value;
- the ack that comes back on the next render sends nothing (no echo);
- 30 more strategy plans inside the same minute: no value until a minute after the last one, then exactly one;
- a journal trade is not held by that minute: it goes out within ~5 s.
Run: PYTHONPATH=. python3 tests/test_journal_bridge_batch_browser.py"""
import functools
import http.server
import os
import shutil
import sys
import tempfile
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("SKIP: playwright not installed (CI installs it from requirements-dev.txt)")
    sys.exit(0)

site = tempfile.mkdtemp()
shutil.copy(os.path.join(ROOT, "modules", "journal_bridge", "index.html"), os.path.join(site, "bridge.html"))
ws = os.path.join(ROOT, "modules", "ws")
parts = open(os.path.join(ws, "21f_ledger_hooks.js"), encoding="utf8").read() + "\n" + open(os.path.join(ws, "22p_ledger_of.js"), encoding="utf8").read()
open(os.path.join(site, "parts.js"), "w", encoding="utf8").write(parts)
# the parent page = Streamlit: counts values, and stubs the two workspace classes the parts hook into
open(os.path.join(site, "parent.html"), "w").write("""<!doctype html><html><body>
<script>
window.vals = []; addEventListener("message", ev => { const d = ev.data || {}; if (d.type === "streamlit:setComponentValue") vals.push(d.value); });
class CandleChart { secMs(){ return 60000; } }
class Panel { syncMarks(){ return 0; } }
</script>
<script src="parts.js"></script>
<iframe id="br" src="bridge.html"></iframe>
<script>
const M = 60000, T0 = 1764000000000;
window.ch = Object.assign(new CandleChart(), {sym:"BTC-USDT", tf:"1m", marks:[], data:[]});
for (let i = 0; i < 30; i++) ch.data.push({t:T0 + i*M, o:100, h:101, l:99, c:100});
window.panel = Object.assign(new Panel(), {chart: ch});
window.tick = k => { const d = ch.data, f = d[d.length-1]; f.c = 100 + k*0.01; f.h = Math.max(f.h, f.c);
  ch.marks = [{t:f.t, p:100 + k*0.01, dir:1, kind:"absorb", n:k}]; panel.syncMarks(); };   // the forming candle's mark moves every tick
window.closeCandle = () => { const d = ch.data, f = d[d.length-1]; d.push({t:f.t + M, o:f.c, h:f.c, l:f.c, c:f.c});
  ch.marks = [{t:f.t, p:f.c, dir:1, kind:"absorb", n:1}]; panel.syncMarks(); };
window.ack = () => { const v = vals[vals.length-1]; const s = Math.max(...v.events.map(e => e.seq));
  document.getElementById("br").contentWindow.postMessage({type:"streamlit:render", args:{acks:{[v.uid]: s}}}, "*"); };
window.br = () => document.getElementById("br").contentWindow.__xpixJournal;
</script></body></html>""")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=site))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/parent.html" % srv.server_address[1]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.clock.install()
    pg.goto(url)
    pg.wait_for_function("() => !!(br() && br().push)")
    n = lambda: pg.evaluate("vals.length")

    for k in range(40):   # 40 ticks, one second apart, all inside the same forming 1m candle
        pg.evaluate("k => tick(k)", k)
        pg.clock.run_for(1000)
    assert n() == 0, "forming-candle marks reached the bridge: %d values in 40 ticks (each one = a full app rerun)" % n()

    pg.evaluate("closeCandle()")
    pg.clock.run_for(3000)
    assert n() == 1, "closed candle: expected 1 value, got %d" % n()
    ev = pg.evaluate("vals[0].events")
    assert len(ev) == 1 and ev[0]["rec"]["src"] == "orderflow" and ev[0]["rec"]["kind"] == "sig", ev

    pg.evaluate("ack()")
    pg.clock.run_for(5000)
    assert n() == 1, "the ack echoed a value back (got %d)" % n()

    for k in range(30):   # 30 new strategy plans inside the next 30 s: batched, at most one value a minute
        pg.evaluate("k => br().push({id:'sig:x' + k, kind:'sig', src:'kzs'})", k)
        pg.clock.run_for(1000)
    assert n() == 1, "plans were not batched: %d values" % n()
    pg.clock.run_for(40000)
    assert n() == 2, "the batch did not go out a minute after the last value (%d)" % n()
    assert len(pg.evaluate("vals[1].events")) == 30

    pg.evaluate("ack()")
    pg.evaluate("br().push({id:'sig:late', kind:'sig'})")
    pg.clock.run_for(2000)
    pg.evaluate("br().push({id:'trade-1', status:'open'})")   # a journal trade must not wait for the plans' minute
    pg.clock.run_for(5000)
    assert n() == 3, "journal trade was not sent within 5 s (%d values)" % n()
    ids = [e["rec"]["id"] for e in pg.evaluate("vals[2].events")]
    assert ids == ["sig:late", "trade-1"], ids
    b.close()
srv.shutdown()
print("OK journal bridge: 0 values in 40 forming-candle ticks, 1 per closed candle, no echo after ack, plans batched per minute, trades within 5 s")
