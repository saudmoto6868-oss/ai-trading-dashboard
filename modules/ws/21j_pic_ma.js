/* PIC-MA-BEGIN X77 moving-average setups - a port of modules/pic_ma.py (same rules, constants, order of arithmetic;
   tests/test_pic_ma_js_parity.py). Rules: docs/X77_PREREG_2026-12-06_MA.md - rules to test, not evidence.
   picMaFind(d) -> hits as picFind. Uses cpAtr, picEma, picInvert, picHit. Long side only; short = mirrored candles. No DOM. */
const PIC_MA_MIN = 40;
const PIC_MA_N = [["pic_ma_ribbon", "5-8-13 trend shift", "تحول الاتجاه 5-8-13"], ["pic_ema_scalp", "EMA 9/21 scalp", "سكالب EMA 9/21"],
  ["pic_wedge_pop", "Wedge pop", "انطلاق الوتد"], ["pic_ema_crossback", "EMA crossback", "ارتداد EMA"],
  ["pic_exhaustion", "Exhaustion fade", "إنهاك الامتداد"]];
function picMaHL(d, f, t){ let hi = f, lo = f;   // bars of the highest high / lowest low in f..t
  for (let j = f + 1; j <= t; j++){ if (d[j].h > d[hi].h) hi = j; if (d[j].l < d[lo].l) lo = j; }
  return [hi, lo]; }
function picMaUp(d){ let g = 0, l = 0; const out = [false];   // RSI(14, Wilder) > 50 = average gain > average loss
  for (let i = 1; i < d.length; i++){ const ch = d[i].c - d[i-1].c, k = Math.min(i, 14);
    g = (g*(k - 1) + Math.max(ch, 0))/k; l = (l*(k - 1) + Math.max(-ch, 0))/k; out.push(g > l); }
  return out; }
function picMaRibbon(d, a, e5, e8, e13){ const n = d.length, st = j => e5[j] > e8[j] && e8[j] > e13[j];   // first bar of 5 > 8 > 13, close on top
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){
    if (!(st(i) && d[i].c > e5[i]) || (st(i-1) && d[i-1].c > e5[i-1])) continue;
    let u = -1;
    for (let j = i - 1; j > i - 11; j--) if (!st(j)){ u = j; break; }
    if (u < 0) continue;
    const lo = picMaHL(d, i - 4, i)[1], entry = d[i].c, stop = d[lo].l - 0.25*a[i], U = [u, d[u].c], L = [lo, d[lo].l];
    const hit = picHit(d, i, entry, stop, entry + 2*(entry - stop), (u < lo ? [U, L] : [L, U]).concat([[i, entry]]));
    if (hit) return hit; }
  return null; }
function picMaScalp(d, a, e9, e21, up, m, sg){ const n = d.length;   // EMA 9 crosses above EMA 21, RSI > 50, MACD > signal
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){
    if (!(e9[i] > e21[i] && e9[i-1] <= e21[i-1] && up[i] && m[i] > sg[i])) continue;
    const entry = d[i].c, hit = picHit(d, i, entry, entry - 1.5*a[i], entry + 3*a[i], [[i - 1, e9[i-1]], [i, e9[i]], [i, entry]]);
    if (hit) return hit; }
  return null; }
function picMaWedge(d, a, e10, e20){ const n = d.length;   // 8 tightening bars under the EMAs, then a close above both and the wedge high
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){
    const [H, L] = picMaHL(d, i - 8, i - 1), p = picMaHL(d, i - 8, i - 5), q = picMaHL(d, i - 4, i - 1);
    const bh = d[H].h, bl = d[L].l, c = d[i].c;
    if (bh - bl > 3*a[i-1] || d[q[0]].h - d[q[1]].l > d[p[0]].h - d[p[1]].l) continue;
    if (!(c > e10[i] && c > e20[i] && c > bh)) continue;
    let m = 0;
    for (let j = i - 10; j < i; j++) if (d[j].c < e20[j]) m++;
    if (m < 5) continue;
    const hit = picHit(d, i, bh, bl, bh + 2*(bh - bl), (H < L ? [[H, bh], [L, bl]] : [[L, bl], [H, bh]]).concat([[i, c]]));
    if (hit) return hit; }
  return null; }
function picMaCross(d, a, e10, e20){ const n = d.length;   // uptrend, pullback touches EMA 20 and holds, close above EMA 10 and the last high
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){ const entry = d[i].c;
    if (!(entry > e10[i] && entry > d[i-1].h)) continue;
    let ok = true, t = -1;
    for (let j = i - 14; j <= i; j++) if (e10[j] <= e20[j]) ok = false;
    for (let j = i - 5; j < i; j++) if (d[j].l <= e20[j] + 0.25*a[j]){ t = j; break; }
    if (!ok || t < 0) continue;
    for (let j = t; j <= i; j++) if (d[j].c < e20[j] - 0.5*a[j]) ok = false;
    const lo = picMaHL(d, t, i)[1], hh = picMaHL(d, i - 29, i)[0], stop = d[lo].l - 0.25*a[i], target = d[hh].h;
    if (!ok || target - entry < entry - stop) continue;
    const hit = picHit(d, i, entry, stop, target, [[t, e20[t]], [lo, d[lo].l], [i, entry]]);
    if (hit) return hit; }
  return null; }
function picMaExh(d, a, e10, e20){ const n = d.length;   // bottom fade: 4 lower closes >= 4 ATR under EMA 20, first close above the last high
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){ const entry = d[i].c;
    if (entry <= d[i-1].h) continue;
    for (let r = i - 1; r > i - 4; r--){
      if (r < i - 1 && d[r+1].c > d[r].h) break;   // an earlier reversal bar: i is not the first
      if (!(d[r].c < d[r-1].c && d[r-1].c < d[r-2].c && d[r-2].c < d[r-3].c && d[r-3].c < d[r-4].c && e20[r] - d[r].c >= 4*a[r])) continue;
      const lo = picMaHL(d, r - 4, i)[1], stop = d[lo].l - 0.25*a[i];
      if (e10[i] - entry < 0.5*(entry - stop)) continue;
      const hit = picHit(d, i, entry, stop, e10[i], [[r - 4, d[r-4].c], [lo, d[lo].l], [i, entry]]);
      if (hit) return hit; } }
  return null; }
function picMaFind(d){
  if (!d || d.length < PIC_MA_MIN) return [];
  const out = [];
  for (let inv = 0; inv < 2; inv++){
    const x = inv ? picInvert(d) : d, a = cpAtr(x, 14), e10 = picEma(x, 10), e20 = picEma(x, 20), e12 = picEma(x, 12), e26 = picEma(x, 26);
    const m = e12.map((v, j) => v - e26[j]);
    const hits = [picMaRibbon(x, a, picEma(x, 5), picEma(x, 8), picEma(x, 13)),
      picMaScalp(x, a, picEma(x, 9), picEma(x, 21), picMaUp(x), m, picEma(m.map(c => ({c})), 9)),
      picMaWedge(x, a, e10, e20), picMaCross(x, a, e10, e20), picMaExh(x, a, e10, e20)];
    hits.forEach((h, k) => { if (!h) return;
      const s = inv ? -1 : 1, N = PIC_MA_N[k];
      out.push({id: N[0] + (inv ? "_short" : "_long"), name: [N[1] + (inv ? " (short)" : " (long)"), N[2] + (inv ? " (بيع)" : " (شراء)")],
        dir: inv ? "short" : "long", state: h.state, entry: s*h.entry, stop: s*h.stop, target: s*h.target,
        i: h.i, pts: h.pts.map(q => [q[0], s*q[1]])}); }); }
  out.sort((x, y) => y.i - x.i);   // stable: ties keep long ids (rule order) before short ids
  return out; }
/* PIC-MA-END */
