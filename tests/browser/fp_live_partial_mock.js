// MOCK-TESTED ONLY. Footprint honesty (2026-12-03): the candle that was already running when live prints started is "partial", the next one is complete;
// a snapshot reloaded after a refresh marks the candle that was still open at save time as partial; the Hyperliquid notice says "live trades only", not "no feed".
// Build: python3 -c "from modules.workspace import build_workspace_html as b; open('/tmp/ws.html','w',encoding='utf8').write(b(['BTC-USDT','ETH-USDT']))"
// Run:   NODE_PATH=$(npm root -g) node tests/browser/fp_live_partial_mock.js /tmp/ws.html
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
  const r = await p.evaluate(() => { const P = Ws.panels.find(q => q.type === 'chart'), ch = P.chart, d = ch.data, n = d.length, ms = d[n - 1].t - d[n - 2].t;   // the mock candles' own spacing
    ch.fp = new Map(); ch._fpLiveFrom = null;
    ch.fpAdd({ t: d[n - 2].t + ms / 2, p: d[n - 2].c, q: 1, side: 'Buy', id: '1' });   // listening starts in the middle of candle n-2
    ch.fpAdd({ t: d[n - 1].t + 10, p: d[n - 1].c, q: 2, side: 'Sell', id: '2' });       // the next candle is seen from its start
    const a = { midPart: !!ch.fp.get(d[n - 2].t).part, nextPart: !!ch.fp.get(d[n - 1].t).part };
    // snapshot saved while candle n-1 was still open, reloaded later
    const key = LS + '_fp|' + P.state.sym + '|' + P.state.tf;
    localStorage.setItem(key, JSON.stringify({ t: d[n - 1].t + ms / 3, max: 0, bars: [[d[n - 8].t, 5, 1, 0, [[d[n - 8].c, 5, 1]]], [d[n - 1].t, 1, 1, 0, [[d[n - 1].c, 1, 1]]]] }));
    ch.fp = new Map(); P.fpLoad();
    a.closedPart = !!ch.fp.get(d[n - 8].t).part;   // n-8: closed well before the save even on the 5m chart over 1m mock candles
    a.openPart = !!ch.fp.get(d[n - 1].t).part;
    // the notice text on a Hyperliquid symbol
    const txt = []; const ft = ch.ctx.fillText; ch.ctx.fillText = function (s, ...q) { txt.push(String(s)); return ft.call(this, s, ...q); };
    const sym0 = ch.sym; ch.sym = 'HL:xyz:GOLD'; ch.fpOn = true; ch.paint(); ch.sym = sym0; ch.ctx.fillText = ft;
    a.hlNote = txt.find(s => /Footprint|الفوت برينت/.test(s)) || ''; return a; });
  chk(r.midPart === true && r.nextPart === false, 'candle running when listening began = partial, next one complete ' + JSON.stringify(r));
  chk(r.closedPart === false && r.openPart === true, 'reloaded snapshot: closed candle kept, still-open candle partial');
  chk(/live trades only|اللايف بس/.test(r.hlNote) && !/no trade-by-trade/.test(r.hlNote), 'Hyperliquid notice: live trades only: ' + r.hlNote.slice(0, 120));
  chk(!errs.length, 'no page errors ' + (errs[0] || ''));
  console.log(bad.length ? 'FAIL' : 'PASS', JSON.stringify({ ok: ok.length, bad }));
  await b.close(); process.exit(bad.length ? 1 : 0);
})();
