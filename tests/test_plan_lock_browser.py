"""Chart setups never flip inside one candle (owner 2026-12-07: "the setup box and its entry / SL / TP lines flip SHORT <-> LONG").
Real headless Chromium, built workspace page, network blocked, mock candles (MOCK-TESTED ONLY).
1) A CandleChart with Elliott / Gann call, harmonic, Kill Zone Sniper, 2.6 and BPR on: many ticks inside the forming candle (close / high /
   low swinging far both ways) leave every plan the same (direction, entry, stop, targets): plans are decided on closed candles only.
2) The scanner plan on a chart panel (PlanLock, 21ea): data pushes that flip the scanner LONG / SHORT on the same closed candle never move
   the drawn plan; the other side only after 3 closed candles; the frozen plan survives a page rebuild (localStorage).
Run: python3 tests/test_plan_lock_browser.py   (WS_HTML=<file> runs part 1 on another build, e.g. the old one)"""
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

path = os.environ.get("WS_HTML") or os.path.join(tempfile.mkdtemp(), "ws.html")
if not os.environ.get("WS_HTML"):
    open(path, "w", encoding="utf-8").write(build_workspace_html(["BTC-USDT"], lang="en"))

TICKS = """() => {
  const w = document.createElement('div'); w.style.cssText = 'position:fixed;left:0;top:0;width:1100px;height:600px;z-index:99999;background:#0b0e11';
  document.body.appendChild(w); const H = 3600000, out = [];
  for (const seed of [3, 7, 11, 19, 23]){
    const ch = new CandleChart(w); ch.tf = '1H'; ch.sym = 'TEST' + seed; ch.ledgerAdd = () => false;
    let s = seed, c = 100; const rnd = () => (s = (s*16807) % 2147483647) / 2147483647, D = [], t1 = Math.floor(Date.now()/H)*H;
    for (let i = 0; i < 300; i++){ const o = c; c = Math.max(1, o*(1 + (rnd() - .5)*0.016 + (rnd() < .05 ? (rnd() < .5 ? -1 : 1)*0.02 : 0)));
      D.push({t:t1 - (299 - i)*H, o, h:Math.max(o, c)*(1 + rnd()*.003), l:Math.min(o, c)*(1 - rnd()*.003), c, v:10 + 500*rnd()}); }
    ch.setData(D, true); ch.ewOn = ch.gannOn = ch.harmOn = ch.kzsOn = ch.s26On = ch.bprOn = true;
    const f = D[299], o = f.o, sigs = new Set(), R = v => v == null ? null : +(+v).toPrecision(8), PL = p => p ? [p.dir, R(p.entry), R(p.stop), (p.tps || []).map(R)] : null;
    for (let k = 0; k < 60; k++){
      const sw = 0.06*Math.sin(k*.7) + 0.03*Math.cos(k*1.9); f.c = o*(1 + sw); f.h = Math.max(o, f.c)*(1 + .01*(k % 3)); f.l = Math.min(o, f.c)*(1 - .01*(k % 4));
      const cx = document.createElement('canvas').getContext('2d'), py = v => 300 - v;   // the chart's own paint / calc methods, as draw() calls them
      ch.PR = ch.PR || 900; ch.PB = ch.PB || 500; ch.paintSchoolTrade(cx, py, 4, 'elliott'); ch.paintSchoolTrade(cx, py, 4, 'gann'); ch.paintHarm(cx, py, 4); ch.paintS26(cx, py); ch.bprCalc();
      const sig = {ew:PL(ch._sc && ch._sc.elliott && ch._sc.elliott.v), gann:PL(ch._sc && ch._sc.gann && ch._sc.gann.v),
        harm:((ch._harm && ch._harm.list) || []).map(h => [h.dir, h.name, h.state, h.plan && R(h.plan.entry), h.plan && R(h.plan.stop)]),
        kzs:(ch.kzsCalc() || []).map(x => [x.side, x.j, R(x.en), R(x.sl), R(x.tp)]),
        s26:((ch._s26 && ch._s26.r) || []).map(p => [p.side, p.kind, R(p.entry), R(p.stop), R(p.tp1), R(p.tp2)]),
        bpr:((ch._bpr && ch._bpr.z) || []).map(z => [z.side, z.state, z.i2, z.plan ? R(z.plan.entry) : null]).concat(((ch._bpr && ch._bpr.ready) || []).map(r => [r.side, r.plan && R(r.plan.entry)]))};
      sigs.add(JSON.stringify(sig)); }
    out.push({seed, n:sigs.size, any:[...sigs][0].length, first:[...sigs][0].slice(0, 300), other:[...sigs].slice(1, 2).map(x => x.slice(0, 300))}); }
  return out; }"""

LOCK = """() => {
  const H = 3600000, bar = Math.floor(Date.now()/H)*H - H, mk = (dir, en) => ({tfc:'1H', tf:'1H', tags:[], zones:[], score:5, max:10, tv:'', trade:'', spark:[], ttype:'Day', ew:null, keys:[],
    dir, bar:null, plan:dir === 'bullish' ? {entry:en, stop:en*0.99, tps:[en*1.02]} : {entry:en, stop:en*1.01, tps:[en*0.98]}});
  const p = Ws.panels.find(q => q.type === 'chart'); p.setTf ? p.setTf('1H') : null; const sym = p.state.sym, tf = p.state.tf;
  const push = sc => { Ws.applyCfg(Object.assign({}, CFG, {scan:{[sym]:{[tf]:sc}}})); const o = p.chart.overlay; return o ? o.dir + '@' + o.plan.entry : 'none'; };
  const seen = [];
  for (let i = 0; i < 30; i++){ const L = mk('bullish', 100), S = mk('bearish', 101); L.bar = S.bar = bar; L.score = S.score = i; seen.push(push(i % 2 ? S : L)); }   // same closed candle, scanner flips every push
  const sameBar = [...new Set(seen)];
  const S1 = mk('bearish', 101); S1.bar = bar + H; const afterOne = push(S1);          // one newer closed candle: the other side still waits
  const S3 = mk('bearish', 101); S3.bar = bar + 3*H; const afterThree = push(S3);      // three closed candles later: the other side is taken
  const L4 = mk('bullish', 100); L4.bar = bar + 4*H; const backOne = push(L4);         // and does not flip straight back
  const nothing = push(null);                                                          // the scanner has no plan now: the frozen one stays
  // a closed candle after the plan touches its stop (bearish: 101 x 1.01): the frozen plan gives way
  const k = PlanLock.m[sym + '|' + tf], t = k.bar + H, rows = [{t, o:101, h:102.5, l:100.5, c:102, v:1}, {t:t + H, o:102, h:102.2, l:101.8, c:102, v:1}];
  const stopped = PlanLock.ended(k.o, k.bar, rows.slice(0, -1));
  return {sameBar, afterOne, afterThree, backOne, nothing, stopped, sym, tf}; }"""

AFTER_RELOAD = """([sym, tf]) => { const p = Ws.panels.find(q => q.type === 'chart' && q.state.sym === sym && q.state.tf === tf); if (!p) return 'no panel';
  const o = p.chart.overlay; return o ? o.dir + '@' + o.plan.entry : 'none'; }"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": 1200, "height": 700})
    errs = []
    p.on("pageerror", lambda e: errs.append(str(e)[:200]))
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
    p.goto("file://" + path + "?blank=1")
    p.wait_for_timeout(1200)
    ticks = p.evaluate(TICKS)
    if os.environ.get("WS_HTML"):   # part 1 only (an old build has no PlanLock)
        print([(t["seed"], t["n"]) for t in ticks])
        sys.exit(0 if all(t["n"] == 1 for t in ticks) else 1)
    p.goto("file://" + path)   # the normal layout: real chart panels
    p.wait_for_timeout(2000)
    lock = p.evaluate(LOCK)
    p.evaluate("() => Ws.save && Ws.save()")
    p.reload()
    p.wait_for_timeout(2000)
    after = p.evaluate(AFTER_RELOAD, [lock["sym"], lock["tf"]])
    b.close()

assert not errs, errs
for t in ticks:
    assert t["n"] == 1, ("a plan changed inside one candle", t)
assert any(len(t["first"]) > 60 for t in ticks), ticks   # at least one chart drew some plan (the check is not empty)
assert lock["sameBar"] == ["bullish@100"], ("flipped on data pushes of one candle", lock)
assert lock["afterOne"] == "bullish@100", lock
assert lock["afterThree"] == "bearish@101", lock
assert lock["backOne"] == "bearish@101", lock
assert lock["nothing"] == "bearish@101", lock
assert lock["stopped"] == "sl", lock   # stop touched by a closed candle -> the lock is released
assert after == "bearish@101", ("frozen plan lost after a page rebuild", after)
print("ok plan lock (mock):", [(t["seed"], t["n"]) for t in ticks], lock["sameBar"], lock["afterThree"], after)
