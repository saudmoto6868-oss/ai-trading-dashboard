/* PIC-BEGIN X77 picture detectors - a port of modules/pic_patterns.py (same rules, same constants, same order of arithmetic;
   tests/test_pic_patterns_js_parity.py). Rules: docs/X77_PREREG_2026-12-06.md - rules to test, not evidence.
   picFind(d): d = closed candles [{t,o,h,l,c,v}], oldest first -> hits, newest first, at most one per id:
   {id, name:[english, arabic], dir, state, entry, stop, target, i, pts:[[bar, price], ...]}.
   Uses cpAtr / cpFractal / cpZigzag from 10_feeds_charts_math.js. No DOM, no chart access. Each rule is written for the long side; the short
   side runs it on mirrored candles. */
const PIC_W = 100, PIC_FRESH = 10, PIC_MIN = 30;
const PIC_IDS = [["pic_qm_bottom", "pic_qm_top"], ["pic_retest_long", "pic_retest_short"],
  ["pic_spring", "pic_upthrust"], ["pic_base_break_long", "pic_base_break_short"]];
const PIC_NAMES = {
  pic_qm_bottom: ["Quasimodo bottom", "كوازيمودو قاع"], pic_qm_top: ["Quasimodo top", "كوازيمودو قمة"],
  pic_retest_long: ["Break and retest (long)", "كسر وإعادة اختبار (شراء)"],
  pic_retest_short: ["Break and retest (short)", "كسر وإعادة اختبار (بيع)"],
  pic_spring: ["Wyckoff spring", "سبرينج وايكوف"], pic_upthrust: ["Wyckoff upthrust", "أبثرست وايكوف"],
  pic_base_break_long: ["Base and break (long)", "قاعدة وكسر (شراء)"],
  pic_base_break_short: ["Base and break (short)", "قاعدة وكسر (بيع)"]};
function picEma(d, p){ let e = d[0].c; const k = 2/(p + 1), out = [];
  for (const b of d){ e = e + (b.c - e)*k; out.push(e); }
  return out; }
function picInvert(d){ return d.map(b => ({o: -b.o, h: -b.l, l: -b.h, c: -b.c})); }
function picHit(d, i, entry, stop, target, pts, touch){   // long hit completed at bar i, or null when the stop was already reached
  const n = d.length;
  for (let j = i + 1; j < n; j++) if (d[j].l <= stop) return null;
  return {i, entry, stop, target, pts, state: touch !== false && d[n-1].c > entry ? "triggered" : "forming"}; }
function picQm(d, a, zz){ const n = d.length;   // Quasimodo bottom: L1, H1, lower low L2, then a close above H1; buy the retest of L1
  for (let k = zz.length - 1; k > 1; k--){ const L2 = zz[k], H1 = zz[k-1], L1 = zz[k-2];
    if (L2[2] !== "L" || L2[1] >= L1[1]) continue;
    let i = -1;
    for (let j = L2[0] + 1; j < n; j++) if (d[j].c > H1[1]){ i = j; break; }
    if (i < n - PIC_FRESH) continue;
    let hi = i, touch = false;
    for (let j = i + 1; j < n; j++){ if (d[j].h > d[hi].h) hi = j; if (d[j].l <= L1[1]) touch = true; }
    const hit = picHit(d, i, L1[1], L2[1] - 0.25*a[i], d[hi].h, [[L1[0], L1[1]], [H1[0], H1[1]], [L2[0], L2[1]], [hi, d[hi].h]], touch);
    if (hit) return hit; }
  return null; }
function picRetest(d, a, piv){ const n = d.length;   // two swing highs at one level, a close above it, then a bullish retest
  const hs = piv.filter(p => p[2] === "H" && p[0] >= n - PIC_W);
  for (let qi = hs.length - 1; qi > 0; qi--){ const q = hs[qi];
    for (let pi = qi - 1; pi >= 0; pi--){ const p = hs[pi];
      if (q[0] - p[0] < 5 || Math.abs(p[1] - q[1]) > 0.25*a[q[0]]) continue;
      const lvl = (p[1] + q[1])/2;
      let b = -1;
      for (let j = p[0]; j < n; j++) if (d[j].c > lvl){ b = j; break; }
      if (b <= q[0]) continue;   // never broken, or a close above the level before the second touch
      let lo = p[0];
      for (let j = p[0]; j < b; j++) if (d[j].l < d[lo].l) lo = j;
      const height = lvl - d[lo].l;
      if (height < a[b]) continue;
      let r = -1, away = d[b].c > lvl + 0.5*a[b];   // away: price first left the level, so the return is a retest
      for (let j = b + 1; j < n; j++){
        if (d[j].c < lvl - 0.25*a[j]) break;
        if (away && Math.abs(d[j].l - lvl) <= 0.25*a[j] && d[j].c > lvl && d[j].c > d[j].o){ r = j; break; }
        if (d[j].c > lvl + 0.5*a[j]) away = true; }
      if (r < n - PIC_FRESH) continue;
      const P = [p[0], p[1]], Q = [q[0], q[1]], LO = [lo, d[lo].l], entry = d[r].c;
      const hit = picHit(d, r, entry, lvl - 0.5*a[r], entry + height, (lo < q[0] ? [P, LO, Q] : [P, Q, LO]).concat([[b, d[b].c], [r, d[r].l]]));
      if (hit) return hit; } }
  return null; }
function picSpring(d, a){ const n = d.length;   // 20-bar range, its low is pierced, a close back inside within 3 bars
  for (let r = n - 1; r > n - PIC_FRESH - 1; r--){
    for (let p = r; p > r - 4; p--){
      if (p < 20) continue;
      let si = p - 20, ri = p - 20;
      for (let j = p - 20; j < p; j++){ if (d[j].l < d[si].l) si = j; if (d[j].h > d[ri].h) ri = j; }
      const S = d[si].l, R = d[ri].h;
      if (R - S > 6*a[p-1] || si > p - 5 || d[p].l >= S) continue;
      let first = -1;
      for (let j = p; j <= r; j++) if (S < d[j].c && d[j].c < R){ first = j; break; }
      if (first !== r) continue;
      let pl = p;
      for (let j = p; j <= r; j++) if (d[j].l < d[pl].l) pl = j;
      if (S - d[pl].l > 1.5*a[p-1]) continue;
      const lo = [si, S], hi = [ri, R];
      const hit = picHit(d, r, d[r].c, d[pl].l, R, (si < ri ? [lo, hi] : [hi, lo]).concat([[pl, d[pl].l], [r, d[r].c]]));
      if (hit) return hit; } }
  return null; }
function picBase(d, a, e10, e20){ const n = d.length;   // tight base of 5-15 bars sitting on EMA 10 / 20, then a close above the base high
  for (let b = n - 1; b > n - PIC_FRESH - 1; b--){
    let hi = b - 1, lo = b - 1, m = 0;
    for (let j = b - 1; j > Math.max(b - 16, -1); j--){
      const th = d[j].h >= d[hi].h ? j : hi, tl = d[j].l <= d[lo].l ? j : lo;
      if (d[th].h - d[tl].l > 1.5*a[b-1]) break;
      hi = th; lo = tl; m = b - j; }
    if (m < 5) continue;
    const bh = d[hi].h, bl = d[lo].l;
    if (!(d[b].c > bh && d[b].c > e10[b] && e10[b] > e20[b])) continue;
    if (bl > e10[b-1] + 0.5*a[b-1] || bl < e20[b-1] - 0.5*a[b-1]) continue;
    let ok = true;
    for (let j = b - m; j < b; j++) if (d[j].c <= e20[j]) ok = false;
    if (!ok) continue;
    const H = [hi, bh], L = [lo, bl];
    const hit = picHit(d, b, bh, bl, bh + 2*(bh - bl), (hi < lo ? [H, L] : [L, H]).concat([[b, d[b].c]]));
    if (hit) return hit; }
  return null; }
function picFind(d){
  if (!d || d.length < PIC_MIN) return [];
  const out = [];
  for (let inv = 0; inv < 2; inv++){
    const x = inv ? picInvert(d) : d, a = cpAtr(x, 14), piv = cpFractal(x, 3);
    const hits = [picQm(x, a, cpZigzag(x, a)), picRetest(x, a, piv), picSpring(x, a), picBase(x, a, picEma(x, 10), picEma(x, 20))];
    hits.forEach((h, k) => { if (!h) return;
      const s = inv ? -1 : 1, id = PIC_IDS[k][inv];
      out.push({id, name: PIC_NAMES[id], dir: inv ? "short" : "long", state: h.state, entry: s*h.entry, stop: s*h.stop, target: s*h.target,
        i: h.i, pts: h.pts.map(q => [q[0], s*q[1]])}); }); }
  out.sort((x, y) => y.i - x.i);   // stable: ties keep long ids (rule order) before short ids
  return out; }
/* PIC-END */
