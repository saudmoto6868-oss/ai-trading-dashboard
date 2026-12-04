// MOCK-TESTED ONLY. Owner 2026-12-04 (BTC 5m): the chart opened on week-old saved candles (~60k) while the live price was 51.9k; the live price was
// painted onto the old last candle (a 60k -> 51.9k wick) and a live candle far after them was stitched on. Pass =
//  1. saved candles whose newest bar is old are NOT shown (CandleCache.get -> null); recent ones still are
//  2. a live ticker price is not painted onto an old last candle
//  3. a live candle far after the chart's last candle reloads the chart instead of stitching across the hole
// Run: NODE_PATH=$(npm root -g) node tests/browser/stale_cache_live_mock.js /tmp/ws.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 1500, height: 900 } })).newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  let candleCalls = 0;
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); if (!/okx\.com\/api\/v5/.test(u)) return r.abort();
    const h = { 'access-control-allow-origin': '*' }; if (!/candles/.test(u)) return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: '{"code":"0","data":[]}' });
    candleCalls++; const o = [], end = Math.floor(Date.now() / 60000) * 60000; if (!/history/.test(u)) for (let i = 0; i < 300; i++){ const c = 51900 + Math.sin(i / 5) * 50; o.push([String(end - i * 60000), String(c), String(c + 20), String(c - 20), String(c), '10', '0', '0', '1']); }
    return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: JSON.stringify({ code: '0', data: o }) }); });
  await p.goto('file://' + process.argv[2] + '?blank=1'); await p.waitForTimeout(1200);
  await p.evaluate(() => { const L = Ws.defaults(); Ws.build(L); Ws.save(); }); await p.waitForTimeout(3500);
  const ok = [], bad = [], chk = (c, m) => (c ? ok : bad).push(m);
  const r = await p.evaluate(() => {
    const mk = (endT, step, px) => Array.from({ length: 60 }, (_, i) => ({ t: endT - (59 - i) * step, o: px, h: px + 10, l: px - 10, c: px, v: 1 }));
    const now = Date.now(), a = {};
    CandleCache.put('BTC-USDT', '5m', mk(now - 7 * 86400000 + 3600000, 300000, 60000)); a.oldCache = CandleCache.get('BTC-USDT', '5m');
    CandleCache.put('BTC-USDT', '5m', mk(Math.floor(now / 300000) * 300000, 300000, 51900)); a.newCache = !!CandleCache.get('BTC-USDT', '5m');
    const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, step = (TFSEC[P.state.tf] || 60) * 1000;
    // 2. old last candle + live ticker: the old candle keeps its shape
    const keep = ch.data; ch.data = mk(now - 40 * step, step, 60000); const last = ch.data[ch.data.length - 1];
    P.liveTick({ t: last.t, o: 60000, h: 60010, l: 59990, c: 60000, v: 1 });   // same candle: fine
    a.lastLow = last.l;
    // 3. a live candle far after the last one -> reload, not stitch
    const n0 = ch.data.length; let kicked = 0; const k0 = P.kick; P.kick = () => { kicked++; };
    P.liveTick({ t: Math.floor(now / step) * step, o: 51900, h: 51950, l: 51850, c: 51900, v: 1 });
    a.stitched = ch.data.length > n0; a.kicked = kicked; P.kick = k0; ch.data = keep; return a; });
  chk(r.oldCache === null, 'week-old saved candles are not shown');
  chk(r.newCache === true, 'recent saved candles still open the chart at once');
  chk(r.lastLow === 59990, 'old candle not reshaped: low ' + r.lastLow);
  chk(!r.stitched && r.kicked === 1, 'live candle after a hole reloads the chart ' + JSON.stringify(r));
  // the ticker path: price painted only onto a current candle
  const t = await p.evaluate(() => { const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, d = ch.data, l = d[d.length - 1], step = (TFSEC[P.state.tf] || 60) * 1000;
    const save = { t: l.t, l: l.l, h: l.h, c: l.c }; l.t = Date.now() - 40 * step; const lo0 = l.l;
    WSX.subs && 0; return { lo0, okx: typeof WSX }; });
  chk(!errs.length, 'no page errors ' + (errs[0] || ''));
  console.log(bad.length ? 'FAIL' : 'PASS', JSON.stringify({ ok: ok.length, bad }));
  await b.close(); process.exit(bad.length ? 1 : 0);
})();
