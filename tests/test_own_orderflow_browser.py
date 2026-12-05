"""Own order flow on a real chart: a CandleChart in headless Chromium with mock candles + mock live prints, the four indicators on,
draws without page errors, fills the read-out (order blocks, nearest above / below in ATR, POC) and never adds a ledger plan.
MOCK-TESTED ONLY (network blocked, no live OKX). Run: python3 tests/test_own_orderflow_browser.py"""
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
shot = os.environ.get("OOF_SHOT")

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 1200, "height": 700})
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)[:200]))
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
    p.goto("file://" + path + "?blank=1")
    p.wait_for_timeout(1200)
    r = p.evaluate("""() => {
      const w = document.createElement('div'); w.style.cssText = 'position:fixed;left:0;top:0;width:1100px;height:600px;z-index:99999;background:#0b0e11';
      document.body.appendChild(w); const ch = new CandleChart(w); ch.tf = '1m';
      let s = 7, c = 100; const rnd = () => (s = (s*16807) % 2147483647) / 2147483647, D = [], t0 = Date.now() - 300*60000;
      for (let i = 0; i < 300; i++){ const o = c; c = Math.max(1, o + (rnd() - .5)*0.6 + (rnd() < .06 ? (rnd() < .5 ? -1 : 1)*(1 + 2*rnd()) : 0));
        D.push({t:t0 + i*60000, o, h:Math.max(o, c) + rnd()*.2, l:Math.min(o, c) - rnd()*.2, c, v:10 + 500*rnd()}); }
      const P = []; for (let i = 0; i < 1500; i++){ const k = D[300 - 1 - Math.floor(i/30)]; P.push({t:k.t + (i % 30)*1500, p:Math.round((k.l + (k.h - k.l)*rnd())*100)/100, q:rnd()*(rnd() < .05 ? 40 : 2), side:rnd() < .5 ? 'Buy' : 'Sell'}); }
      P.sort((a, b) => a.t - b.t); ch.flowT = P; let led = 0; ch.ledgerAdd = () => led++;
      if (typeof ch.setData === 'function') ch.setData(D, true); else ch.data = D;
      ch.oobOn = ch.olvOn = ch.ovpOn = ch.oabOn = true; ch.draw();
      const R = ch._oof || ch.oofCalc();
      return {n: ch.data.length, ob: R.ob.length, up: R.up, dn: R.dn, poc: R.vp && R.vp.poc, ab: R.ab.length, led}; }""")
    p.wait_for_timeout(300)
    if shot:
        p.screenshot(path=shot)
    assert not errs, errs
    assert r["n"] == 300 and r["ob"] > 0, r
    assert r["poc"] is not None, r
    assert r["up"] or r["dn"], r
    assert r["led"] == 0, ("own order flow must not add ledger plans", r)
    b.close()
print("ok own order flow on a chart (mock):", r)
