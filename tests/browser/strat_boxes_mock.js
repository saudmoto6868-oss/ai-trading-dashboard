// MOCK-TESTED ONLY (no network). Strategy setup boxes: injects 3 marks into CFG.strat on the first chart, checks they are drawn
// (labels recorded), a real click on a label hides that strategy (saved), and the "show all" chip brings it back.
// Run:  NODE_PATH=$(npm root -g) node tests/browser/strat_boxes_mock.js /abs/path/to/workspace_app.html
const { chromium } = require('playwright');
function candles(n, endMs, bar) {
  let seed = 7, px = 3850; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; const rows = [];
  for (let i = 0; i < n; i++) { const o = px, c = o + (rnd() - 0.5) * 6, h = Math.max(o, c) + rnd() * 2, l = Math.min(o, c) - rnd() * 2;
    rows.push([String(endMs - i * bar), o.toFixed(2), h.toFixed(2), l.toFixed(2), c.toFixed(2), '100', '0', '0', '1']); px = c; }
  return rows;
}
(async () => {
  const file = process.argv[2];
  if (!file) { console.log('usage: node strat_boxes_mock.js <abs path to workspace_app.html>'); process.exit(2); }
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 1700, height: 950 } })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.route('**/*', r => {
    const u = r.request().url(); if (u.startsWith('file:')) return r.continue();
    if (u.includes('okx.com')) { const body = u.includes('/market/candles') ? { code: '0', msg: '', data: candles(320, Date.now(), 900000) } : { code: '0', msg: '', data: [] };
      return r.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(body) }); }
    return r.abort();
  });
  await p.goto('file://' + file); await p.waitForTimeout(3000);
  await p.evaluate(() => {
    const pn = Ws.panels.find(q => q.type === 'chart'), ch = pn.chart, D = ch.data, sym = ch.sym, tf = ch.tf, n = D.length;
    const mk = (i, key, side, col) => { const e = D[i].c, s = side === 'LONG' ? e - 2 : e + 2, t = side === 'LONG' ? e + 3 : e - 3;
      return { key, school: 'test', colour: col, side, t: D[i].t, te: D[Math.min(n - 1, i + 2)].t, entry: e, stop: s, target: t, why: 'time', r: 1.5 }; };
    CFG.strat = { [sym + '|' + tf]: { symbol: sym, tf, bars: n, note: 'mock', marks: [mk(n - 8, 'mock_a', 'LONG', '#4da3ff'), mk(n - 6, 'mock_b', 'SHORT', '#f0b429'), mk(n - 4, 'mock_c', 'LONG', '#db61a2')] } };
    ch.draw(); window._offByDefault = ch.stratOn !== true && !(ch._strLbl || []).length;   // owner 2026-12-05: off unless turned on
    ch.stratOn = true; ch.draw();
  });
  await p.waitForTimeout(600);
  const before = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart').chart; const r = ch.cv.getBoundingClientRect();
    return { labels: (ch._strLbl || []).map(b => ({ ...b })), cv: { left: r.left, top: r.top } }; });
  const okDrawn = before.labels.length >= 2;
  if (okDrawn) { const L = before.labels[0]; await p.mouse.click(before.cv.left + L.x + 3, before.cv.top + L.y + L.h / 2); await p.waitForTimeout(500); }
  const hid = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart').chart; ch.draw(); return { off: (ch.st.strat || {}).off || [], chip: ch._strChip ? { ...ch._strChip } : null }; });
  const okHide = hid.off.length === 1 && hid.chip !== null;
  if (hid.chip) { await p.mouse.click(before.cv.left + hid.chip.x + 5, before.cv.top + hid.chip.y + 5); await p.waitForTimeout(500); }
  const shown = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart').chart; ch.draw(); return { off: (ch.st.strat || {}).off || [] }; });
  const okShow = shown.off.length === 0;
  console.log(JSON.stringify({ drawn: before.labels.length, hid, shown }));
  const okOff = await p.evaluate(() => window._offByDefault === true);
  console.log((okOff && okDrawn && okHide && okShow && errs.length === 0 ? 'PASS' : 'FAIL') + ' errors ' + errs.length + ' ' + errs.slice(0, 2).join(' | '));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
