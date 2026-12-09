// MOCK-TESTED ONLY. BPR indicator (21g_bpr.js, owner 2026-12-04): a bearish FVG then an overlapping bullish FVG on the newest candles ->
// a bullish BPR zone is drawn, the hover card names it (BPR) with its own ledger record line, and the new BPR goes to the ledger as src "bpr".
// Build: python3 -c "from modules.workspace import build_workspace_html as b; open('/tmp/ws.html','w',encoding='utf8').write(b(['BTC-USDT','ETH-USDT']))"
// Run:   NODE_PATH=$(npm root -g) node tests/browser/bpr_mock.js /tmp/ws.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 2600, height: 1100 } })).newPage(); /* layout A: four charts share 44% of the width; a wide screen keeps each chart near its old size */ const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  const rows = (n, end, step) => { const o = []; let c = 100; for (let i = 0; i < n; i++) { const t = end - i * step; c += Math.sin(i / 7); o.push([String(t), String(c), String(c + 1), String(c - 1), String(c), '10', '0', '0', '1']); } return o; };
  await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); if (!/okx\.com\/api\/v5/.test(u)) return r.abort();
    const h = { 'access-control-allow-origin': '*' }; if (!/candles/.test(u)) return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: '{"code":"0","data":[]}' });
    const after = +(new URL(u).searchParams.get('after')) || Math.floor(Date.now() / 60000) * 60000 + 60000;
    return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: JSON.stringify({ code: '0', data: /history/.test(u) ? [] : rows(300, after - 60000, 60000) }) }); });
  await p.goto('file://' + process.argv[2] + '?blank=1'); await p.waitForTimeout(1200);
  await p.evaluate(() => { const L = Ws.defaults(); Ws.build(L); Ws.save(); }); await p.waitForTimeout(3500);
  const ok = [], bad = [], chk = (c, m) => (c ? ok : bad).push(m);
  const r = await p.evaluate(() => { const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, d = ch.data, n = d.length, got = [];
    const pat = [[100, 101, 99, 100], [100, 100.5, 95, 96], [96, 97, 94, 95], [95, 96, 94, 95], [95, 99.5, 95, 99], [99, 103, 98.5, 102], [103, 103.2, 99.8, 100]];   /* last CLOSED close 100: near the 98.5 entry -> a READY trade */
    const base = n - 1 - pat.length; ch.data = d.map((k, i) => { const q = i < base || i === n - 1 ? [100, 100.5, 99.5, 100] : pat[i - base];   /* the pattern ends on the newest CLOSED candle; the last bar is the forming one, which BPR ignores (PlanLock.closed, 530d7db6, 2026-12-07) */ return Object.assign({}, k, { o: q[0], h: q[1], l: q[2], c: q[3] }); });
    Ledger.bridge = () => ({ push: rec => got.push(rec) });
    const it = P.indItems.find(x => x.id === 'bpr'); it.set(true); ch._bpr = null; ch.calcEma && ch.calcEma(); ch.r = ch.data.length - 1 + 4; ch.paint();
    const Z = ch.bprCalc(), z = Z[Z.length - 1], rec = ch.ihRecord().filter(q => q[0] === 'bpr' && q[1] === 'r').sort((a, b) => b[4] * b[5] - a[4] * a[5])[0] || [0, 0, -99, -99, 0, 0], x = rec[2] + rec[4] / 2, y = rec[3] + Math.max(1, Math.min(rec[5], ch.PB - rec[3])) / 2;   /* the visible part of the zone box as drawn */
    const txt = []; const ft = ch.ctx.fillText; ch.ctx.fillText = function (s, ...q) { txt.push(String(s)); return ft.call(this, s, ...q); }; ch.paint(); ch.ctx.fillText = ft;
    const ids = ch.ihAt(x, y), info = ch.ihInfo('bpr'), sent = got.filter(g => g.src === 'bpr'), ready = ch._bpr.ready, table = txt.filter(s => /BPR ready trades|صفقات BPR جاهزة|^A\+? |^B /.test(s));
    return { ready: ready.map(r => [r.grade, r.side, r.kind, r.plan.entry]), table, grade: z.f && z.f.grade, nZ: Z.length, z: { side: z.side, lo: z.lo, hi: z.hi, state: z.state, i2: z.i2, n: ch.data.length }, ids, name: info.name, src: info.src, sent, saved: !!P.state.bpr }; });
  chk(r.nZ >= 1 && r.z.side === 1 && r.z.lo === 97 && r.z.hi === 98.5 && r.z.state === 'fresh' && r.z.i2 === r.z.n - 3, 'bullish BPR 97-98.5 found on the newest candles ' + JSON.stringify(r.z));
  chk(r.ids.includes('bpr') && /BPR/.test(r.name), 'hover card names BPR ' + JSON.stringify(r.ids) + ' ' + r.name);
  chk(/Ledger/.test(r.src), 'card shows the BPR ledger line: ' + r.src);
  const s = r.sent[0] || {};
  chk(r.sent.length === 1 && /^(A\+|A|B|C) fvg$/.test(s.sub) && s.sub.split(' ')[0] === r.grade && s.dir === 'long' && s.entry === 98.5 && s.sl < 97 && s.tps.length === 2 && s.tps[0] > 98.5, 'new BPR sent to the ledger with its formation plan ' + JSON.stringify(s).slice(0, 200));
  chk(r.saved, 'the switch is saved with the chart');
  chk(r.ready.length >= 1 && r.ready[0][1] === 1 && r.ready[0][3] === 98.5 && r.table.some(t => /BPR ready trades|صفقات BPR جاهزة/.test(t)) && r.table.length >= 2, 'ready trade listed in the table ' + JSON.stringify(r.ready) + ' ' + JSON.stringify(r.table));
  chk(!errs.length, 'no page errors ' + (errs[0] || ''));
  console.log(bad.length ? 'FAIL' : 'PASS', JSON.stringify({ ok: ok.length, bad }));
  await b.close(); process.exit(bad.length ? 1 : 0);
})();
