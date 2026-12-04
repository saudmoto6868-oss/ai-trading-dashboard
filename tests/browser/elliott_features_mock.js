// MOCK-TESTED ONLY. Pass = with Elliott, Gann, Harmonic, chart patterns, candlestick patterns and liquidity ON, the chart paints with no page errors, and the new
// Elliott pieces answer: count, shape label, sub-count, frame box rows (1Y..1m), X key toggles the expected-zone box.
// Build: python3 -c "from modules.workspace import build_workspace_html as b; open('/tmp/ws.html','w',encoding='utf8').write(b(['BTC-USDT','ETH-USDT']))"
// Run:   NODE_PATH=$(npm root -g) node tests/browser/elliott_features_mock.js /tmp/ws.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1194/chrome-linux/chrome' }).catch(() => chromium.launch());
  const p = await (await b.newContext({ viewport: { width: 1500, height: 900 } })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  // zig-zag closes: legs of 6-14 % so every swing size finds pivots
  const rows = (n, end, step) => { const o = []; for (let i = 0; i < n; i++) { const t = end - i * step, k = n - i;
    const c = 100 + 12 * Math.sin(k / 9) + 5 * Math.sin(k / 3.3) + k * 0.03; o.push([String(t), String(c), String(c + 0.8), String(c - 0.8), String(c), '10', '10', '10', '1']); } return o; };
  await p.route('**/*', async r => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); if (!/okx\.com\/api\/v5/.test(u)) return r.abort();
    const h = { 'access-control-allow-origin': '*' }; if (!/candles/.test(u)) return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: '{"code":"0","data":[]}' });
    const bar = new URL(u).searchParams.get('bar') || '1H', stepMs = ({ '1m': 6e4, '5m': 3e5, '15m': 9e5, '1H': 36e5, '4H': 144e5, '1D': 864e5, '1Dutc': 864e5, '1W': 6048e5, '1Wutc': 6048e5, '1M': 2592e6, '1Mutc': 2592e6 })[bar] || 36e5;
    const after = +(new URL(u).searchParams.get('after')) || Math.floor(Date.now() / stepMs) * stepMs + stepMs;
    return r.fulfill({ status: 200, contentType: 'application/json', headers: h, body: JSON.stringify({ code: '0', data: /history/.test(u) ? [] : rows(300, after - stepMs, stepMs) }) }); });
  await p.goto('file://' + process.argv[2] + '?blank=1'); await p.waitForTimeout(1200);
  await p.evaluate(() => { Ws.build(Ws.defaults()); Ws.save(); }); await p.waitForTimeout(3500);
  const out = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart;
    ch.ewOn = true; ch.gannOn = true; ch.harmOn = true; ch.liqOn = true; ch.cpOn = true; ch.cdlOn = true; ch.cdlNeutral = true; ch.draw();
    const list = ch.ewCount(), sub = ch.ewCount(1.0);
    return { bars: ch.data.length, count: list.length, top: list[0] ? list[0].pts.length + '/' + list[0].abc.length : '-', sub: sub.length,
             shape: ch.ewShapeLabel(), forming: !!ch._ewf, zz: ch.ewZZ().length, projOn: CandleChart.projOn }; });
  console.log('state', JSON.stringify(out));
  await p.waitForTimeout(4000);   // let the frame box fetch its frames
  const box = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart; ch.draw();
    const st = ch._ewMtf || {}; return Object.keys(st).filter(k => st[k] && st[k].v).map(k => k.split('|')[1] + ':' + st[k].v.line); });
  console.log('frame rows', box.length, JSON.stringify(box.slice(0, 9)));
  const tools = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart, d = ch.data, n = d.length;
    const pt = (i, p) => ({ t: d[i].t, p }); const before = ch.draws.length;
    ['fibext', 'fibchan', 'fibtime', 'fibfan', 'gannfan', 'gann12', 'regch', 'fibarc', 'fibspiral', 'fibspeed', 'gannbox', 'pitchfork'].forEach((ty, k) => ch.draws.push({ id: 9e9 + k, type: ty,
      pts: [pt(n - 80, d[n - 80].l), pt(n - 50, d[n - 50].h), pt(n - 30, d[n - 30].l)].slice(0, ['fibext', 'fibchan', 'pitchfork'].includes(ty) ? 3 : 2), pfm: ty === 'pitchfork' ? 'mod' : undefined, lv: ty === 'fibfan' ? [0, .5, 1] : undefined }));
    ch.afibOn = true; ch.cpOn = true; ch.cdlOn = true; ch.ewoOn = true; ch.kelOn = true; ch.supOn = true; ch.ichOn = true; ch.calcEma();
    ch.draw(); ch.draws.slice(before).forEach(x => { ch.openEditor(x); ch.closeEditor(); }); const ok = ch.draws.slice(before).every(x => ch.hit(x, -999, -999) === null); ch.draws.splice(before); ch.draw(); const ewo = !!(ch.ewoV && ch.ewoV.some(v => v != null)) && ch.subActive().includes('ewo'); const kel = !!(ch.kelV && ch.kelV.up.some(v => v != null)), sup = !!(ch.supV && ch.supV.v.some(v => v != null)); const D = ch.data, N = D.length, I = ch.ichV, w = D.slice(N - 9), tenOk = I && Math.abs(I.ten[N-1] - (Math.max(...w.map(b => b.h)) + Math.min(...w.map(b => b.l)))/2) < 1e-9, w26 = D.slice(N - 26), kijOk = I && Math.abs(I.kij[N-1] - (Math.max(...w26.map(b => b.h)) + Math.min(...w26.map(b => b.l)))/2) < 1e-9, cloudOk = I && I.sa.length === N + 26 && Math.abs(I.sa[N-1+26] - (I.ten[N-1] + I.kij[N-1])/2) < 1e-9 && I.sb[N-1+26] != null; ch.kelOn = false; ch.supOn = false; ch.ichOn = false; ch.afibOn = false; ch.ewoOn = false; return ok && ewo && kel && sup && tenOk && kijOk && cloudOk; });
  console.log('drawing tools (fib ext / channel / time / fan, gann fan / 12, regression) painted', tools ? 'ok' : 'FAIL');
  await p.keyboard.press('x'); const off = await p.evaluate(() => CandleChart.projOn); await p.keyboard.press('x'); const on = await p.evaluate(() => CandleChart.projOn);
  const scen = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart; ch.ewOn = true; ch.draw();
    const S = ch.ewScenarios(), H = ch.ewHistShapes(), bx = (ch._boxX || []).length; (ch._boxX || []).forEach(b => b.fn()); const closed = CandleChart.scenOn === false && CandleChart.mtfOn === false;
    CandleChart.scenOn = true; CandleChart.mtfOn = true; ch.draw(); return { rows: S ? S.rows.length : 0, now: S ? S.now : '', hist: H.length, names: [...new Set(H.map(h => h.name))].join(','), bx, closed }; });
  console.log('scenarios', JSON.stringify(scen));
  if (!(scen.rows >= 2 && scen.hist >= 1 && scen.bx >= 1 && scen.closed)) errs.push('scenarios table / history shapes / x close failed');
  const gctx = await p.evaluate(() => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart; ch.ichOn = true; ch.supOn = true; ch.calcEma(); const o = Guide.schoolsCtx(ch), L = ch.data[ch.data.length-1], keep = {...L}; L.h = L.h * 1.2; L.l = L.l * 0.8; L.c = L.l; const o2 = Guide.schoolsCtx(ch); Object.assign(L, keep); o.same_after_forming_change = JSON.stringify([o.school_trades, o.candles_last_bar, o.chart_patterns, o.harmonic]) === JSON.stringify([o2.school_trades, o2.candles_last_bar, o2.chart_patterns, o2.harmonic]); ch.ichOn = false; ch.supOn = false; return o; });
  const pal = await p.evaluate(() => new Promise(res => { const ch = Ws.panels.find(q => q.type === 'chart' && q.chart && q.chart.data.length).chart;
    const real = ch.patScan(), L = ch.data[ch.data.length-1], keep = {...L}; L.h *= 1.3; L.l *= 0.7; L.c = L.l; const same = JSON.stringify(ch.patScan()) === JSON.stringify(real); Object.assign(L, keep);   // the forming bar never changes the hits
    const scan = ch.patScan; ch.patScan = () => [{id:'cdl', school:'Candles', name:'Hammer', dir:'buy', why:''}, {id:'ew', school:'Elliott', name:'zigzag', dir:null, why:''}];
    ch.palertOn = true; ch._paKey = null; ch.paint(); const b = ch._paBox, shown = !!b && b.style.display !== 'none', blink = shown && b.querySelector('.palb').classList.contains('blink');
    b.querySelector('.palb').click(); const rows = b.querySelectorAll('.palr').length; b.querySelector('.palall').click(); const on = !!(ch.indInfo('cdl') || {}).on && !!(ch.indInfo('ew') || {}).on;
    ch.palertOn = false; ch.paint(); const off = b.style.display === 'none'; ch.patScan = scan; ch.palertOn = true; ch._paKey = null; res({real: real.length, same, shown, blink, rows, on, off}); }));
  console.log('pattern alert', JSON.stringify(pal));
  if (!(pal.same && pal.shown && pal.blink && pal.rows === 2 && pal.on && pal.off)) errs.push('pattern alert light failed');
  console.log('guide schools ctx', JSON.stringify(gctx).slice(0, 400));
  if (!(gctx.elliott && gctx.elliott.scenarios.length && gctx.trend_tools && gctx.trend_tools.ichimoku && gctx.trend_tools.supertrend && gctx.note && gctx.same_after_forming_change)) errs.push('guide schools context missing');
  console.log('X toggles', off === false && on === true ? 'ok' : 'FAIL', 'errors', errs.length, errs.slice(0, 3).join(' | '));
  await b.close(); process.exit(errs.length || !tools || off !== false || on !== true ? 1 : 0);
})();
