// MOCK-TESTED ONLY. CVD pane (paintCvd) + footprint coverage notice (paintFp, 2026-11-24): 3 candles get fake footprint trades -> CVD says "real on 3/N",
// the real part is computed from the trades (buy - sell), the rest is the candle-shape estimate; the footprint notice counts the same candles; the hover card names the CVD pane.
// Build: python3 -c "from modules.workspace import build_workspace_html as b; open('/tmp/ws.html','w',encoding='utf8').write(b(['BTC-USDT','ETH-USDT']))"
// Run:   NODE_PATH=$(npm root -g) node tests/browser/cvd_pane_mock.js /tmp/ws.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 1500, height: 900 } })).newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  const rows = (n, end, step) => { const o = []; let c = 100; for (let i = 0; i < n; i++) { const t = end - i * step; c += Math.sin(i / 7); o.push([String(t), String(c), String(c + 1), String(c - 1), String(c), '10', '0', '0', '1']); } return o; };
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); if (!/okx\.com\/api\/v5/.test(u)) return r.abort();
    const h = { 'access-control-allow-origin': '*' }; if (!/candles/.test(u)) return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: '{"code":"0","data":[]}' });
    const after = +(new URL(u).searchParams.get('after')) || Math.floor(Date.now() / 60000) * 60000 + 60000;
    return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: JSON.stringify({ code: '0', data: /history/.test(u) ? [] : rows(300, after - 60000, 60000) }) }); });
  await p.goto('file://' + process.argv[2] + '?blank=1'); await p.waitForTimeout(1200);
  await p.evaluate(() => { const L = Ws.defaults(); Ws.build(L); Ws.save(); }); await p.waitForTimeout(3500);
  const ok = [], bad = [], chk = (c, m) => (c ? ok : bad).push(m);
  const r = await p.evaluate(() => { const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, d = ch.data, n = d.length;
    ch.fp = new Map(); [n - 3, n - 2, n - 1].forEach((i, j) => ch.fp.set(d[i].t, { px: new Map([[d[i].c, { b: 10 + j, s: 4 }]]), b: 10 + j, s: 4 }));
    const it = P.indItems.find(x => x.id === 'cvd'); it.set(true); ch.fpOn = true; ch.paint();
    const i1 = n - 1, i0 = Math.max(0, n - 40), S = ch.cvdSeries(i0, i1), real = S.filter(q => q.real);
    const pane = ch._panes.find(q => q.k === 'cvd'), hit = pane ? ch.ihAt(50, pane.y0 + pane.h / 2) : [];
    // estimate for a candle without trades: v * ((c-l)-(h-c))/(h-l)
    const e = S.find(q => !q.real), k = d[e.i], est = k.v * (((k.c - k.l) - (k.h - k.c)) / (k.h - k.l));
    return { real: real.map(q => q.d), nS: S.length, pane: !!pane, hit, estOk: Math.abs(e.d - est) < 1e-9, fpHave: ch.fpHave, info: ch.indInfo('cvd'), saved: !!P.state.cvd }; });
  chk(JSON.stringify(r.real) === '[6,7,8]', 'real delta = buy - sell on the 3 footprint candles ' + JSON.stringify(r.real));
  chk(r.estOk, 'other candles use the candle-shape estimate');
  chk(r.pane && r.hit[0] === 'cvd', 'CVD pane drawn and named by the hover card ' + JSON.stringify(r.hit));
  chk(r.fpHave && r.fpHave.have === 3 && r.fpHave.tot > 3, 'footprint notice counts 3 real candles ' + JSON.stringify(r.fpHave));
  chk(r.info && /CVD/.test(r.info.label) && r.saved, 'menu row + saved state');
  // OKX taker volume per candle (CFG.taker): every candle but the 2 newest -> CVD switches to that one source; uncovered candles stay flat; a candle missing a piece is not real
  const tk = await p.evaluate(() => { const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, d = ch.data, n = d.length, dt = ch.secMs();
    const sym = String(ch.sym), key = sym.split('-')[0].toUpperCase() + '|SPOT', t0 = d[0].t, idx = [], b = [], s = [];
    for (let i = 0; i < n - 2; i++){ idx.push(Math.round((d[i].t - t0) / dt)); b.push(10 + i % 3); s.push(4); }
    // the mock candles are 1 minute apart on a 5m chart: rows are placed at each candle's own time, one row per candle
    CFG.taker = { [key]: { '5m': { t0, dt, i: d.slice(0, n - 2).map(k => (k.t - t0) / dt), b, s } } }; ch._tk = null;
    const i1 = n - 1, i0 = Math.max(0, n - 40), S = ch.cvdSeries(i0, i1), real = S.filter(q => q.real);
    const txt = []; const ft = ch.ctx.fillText; ch.ctx.fillText = function (x, ...q) { txt.push(String(x)); return ft.call(this, x, ...q); }; ch.paint(); ch.ctx.fillText = ft;
    const fpTxt = []; ch.fp = new Map(); ch.fpOn = true; const bw0 = ch.bw, r0 = ch.r; ch.bw = 30; ch.r = n - 1; /* wider candles: keep the view on the data, else it scrolls past the last candle */ const ft2 = ch.ctx.fillText; ch.ctx.fillText = function (x, ...q) { fpTxt.push(String(x)); return ft2.call(this, x, ...q); }; ch.paint(); ch.ctx.fillText = ft2; ch.bw = bw0; ch.r = r0;
    const okxDelta = fpTxt.filter(x => /^Δ [+−][\d.k]+ OKX$/.test(x)).length;
    const out = { okxDelta, src: ch._cvdSrc, n: S.length, real: real.length, lastTwo: S.slice(-2).map(q => [q.real, q.d]), firstD: S[0].d, title: txt.find(x => /^CVD ·/.test(x)) || '', sym };
    // a source period that needs 3 rows per candle but has 1: no candle is real -> not used
    CFG.taker = { [key]: { '5m': { t0, dt: dt / 3, i: d.slice(0, n - 2).map(k => Math.round((k.t - t0) / (dt / 3))), b, s } } }; ch._tk = null;
    out.partialMap = ch.takerMap(); ch.cvdSeries(i0, i1); out.partialSrc = ch._cvdSrc;
    CFG.taker = {}; ch._tk = null; ch.cvdSeries(i0, i1); out.backSrc = ch._cvdSrc; return out; });
  chk(tk.src === 'taker' && tk.real === tk.n - 2 && JSON.stringify(tk.lastTwo) === '[[false,0],[false,0]]', 'taker mode: real on all but the 2 unpublished candles, which stay flat ' + JSON.stringify(tk));
  chk(tk.firstD >= 6 && tk.firstD <= 8, 'delta = buy - sell (buy 10-12, sell 4): ' + tk.firstD);
  chk(/OKX taker buy − sell of .* spot \(5m\)/.test(tk.title), 'title names the source: ' + tk.title);
  chk(tk.backSrc === 'fp', 'no taker data -> back to footprint / estimate');
  chk(tk.okxDelta > 0, 'footprint shows the real OKX delta under candles with no per-price data: ' + tk.okxDelta);
  chk(tk.partialMap === null && tk.partialSrc === 'fp', 'a candle missing pieces is never counted as real');
  chk(!errs.length, 'no page errors ' + (errs[0] || ''));
  console.log(bad.length ? 'FAIL' : 'PASS', JSON.stringify({ ok: ok.length, bad }));
  await b.close(); process.exit(bad.length ? 1 : 0);
})();
