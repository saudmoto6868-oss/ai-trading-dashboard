// MOCK-TESTED ONLY (mocked OKX candles). Owner 2026-12-05: "the chart keeps blinking, and after a refresh my enlarged widget goes small again".
// (1) new page data (Ws.applyCfg, as Streamlit sends every few minutes) keeps the SAME chart objects (no rebuild = no blink) and a maximized
// widget stays maximized; taker / ledger / strategy data no longer force a frame reload. (2) A maximized widget is maximized again after a reload.
// Run: NODE_PATH=$(npm root -g) node tests/browser/stable_refresh_mock.js /tmp/ws.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 1600, height: 950 } })).newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  const H = 3600000, T0 = Math.floor(Date.now() / H) * H - 200 * H, bars = [];
  for (let i = 0; i < 200; i++) { const c = 100 + Math.sin(i / 9) * 4; bars.push([String(T0 + i * H), String(c), String(c + 1), String(c - 1), String(c + .2), '10', '0', '0', '1']); }
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); if (!/okx\.com/.test(u)) return r.abort();
    return r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ code: '0', msg: '', data: /candles/.test(u) ? bars.slice().reverse() : [] }) }); });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(3000);
  const r1 = await p.evaluate(() => {
    const charts = Ws.panels.filter(q => q.type === 'chart'), c0 = charts[0], objs = charts.map(q => q.chart);
    const other = Ws.panels.find(q => q.type !== 'chart'); other.toggleMax();
    const okNews = Ws.applyCfg(Object.assign({}, CFG, { news: [{ title: 'x', t: Date.now() }] }));
    const okTaker = Ws.applyCfg(Object.assign({}, CFG, { taker: { 'BTC-USDT': { '5m': [[Date.now(), 1, 2]] } }, ledger: { n: 1 }, strat: {} }));
    const same = Ws.panels.filter(q => q.type === 'chart').every((q, i) => q.chart === objs[i]);
    const o2 = Ws.panels.find(q => q.type === other.type);
    c0.toggleMax();
    return { okNews, okTaker, same, otherMax: !!o2.max, chartMax: !!c0.max, n: Ws.panels.length }; });
  await p.waitForTimeout(500); await p.reload(); await p.waitForTimeout(3000);
  const r2 = await p.evaluate(() => ({ maxN: Ws.panels.filter(q => q.max).length, chartMax: Ws.panels.filter(q => q.type === 'chart' && q.max).length, n: Ws.panels.length }));
  console.log(JSON.stringify({ r1, r2 }), 'errors', errs.length, errs[0] || '');
  const ok = r1.okNews && r1.okTaker && r1.same && r1.otherMax && r1.chartMax && r2.chartMax === 1 && r2.n === r1.n && !errs.length;
  console.log(ok ? 'PASS' : 'FAIL'); await b.close(); process.exit(ok ? 0 : 1);
})();
