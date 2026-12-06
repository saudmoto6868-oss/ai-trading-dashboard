/* PICSMC-BEGIN X77 SMC picture detectors = modules/pic_smc.py, line by line (tests/test_pic_smc_js_parity.py).
   Rules: docs/X77_PREREG_2026-12-06_SMC.md - rules to test, not evidence. Long side only; short = mirrored candles.
   Uses cpAtr / cpFractal / cpZigzag and picInvert / picHit / PIC_FRESH / PIC_MIN (21i). No DOM. */
const PIC_SMC_IDS = ["m1", "m2", "m3", "fakeout", "flag_limit", "compression"];
const PIC_SMC_NAMES = [["Model 1: sweep + shift + FVG", "نموذج 1: سحب سيولة + تحول + فجوة"], ["Model 2: + inducement", "نموذج 2: + إغراء"],
  ["Model 3: + OTE", "نموذج 3: + OTE"], ["False breakout", "كسر كاذب"], ["Flag limit", "فلاج ليمت"], ["Compression into a level", "انضغاط نحو مستوى"]];
function picSmcTouch(d, i, e){ for (let j = i + 1; j < d.length; j++) if (d[j].l <= e) return true;
  return false; }
function picSmcLvl(d, a, piv, k, f){ const n = d.length, ps = piv.filter(p => p[2] === k && p[0] >= n - 60);   // two pivots at one level
  for (let qi = ps.length - 1; qi > 0; qi--) for (let pi = qi - 1; pi >= 0; pi--){ const p = ps[pi], q = ps[qi];
    if (q[0] - p[0] < 5 || Math.abs(p[1] - q[1]) > 0.25*a[q[0]]) continue;
    const h = f(p, q, (p[1] + q[1])/2);
    if (h) return h; }
  return null; }
function picSmcModels(d, a, piv, piv2){ const n = d.length, out = [null, null, null], lows = piv.filter(p => p[2] === "L");
  for (let k = lows.length - 1; k >= 0 && lows[k][0] >= n - 65; k--){ const p = lows[k];   // sweep of p, shift above H, FVG
    let s = -1, r = -1, i = -1, c = -1, H = null;
    for (let j = p[0] + 4; j < n; j++) if (d[j].l < p[1]){ s = j; break; }
    if (s < 0 || s - p[0] > 40 || (k + 1 < lows.length && lows[k+1][0] + 3 < s)) continue;
    for (let j = s; j < Math.min(s + 4, n); j++) if (d[j].c > p[1]){ r = j; break; }
    for (const q of piv) if (q[2] === "H" && q[0] + 3 < s) H = q;
    if (r < 0 || !H) continue;
    for (let j = r; j < Math.min(s + 16, n); j++) if (d[j].c > H[1]){ i = j; break; }
    if (i < n - PIC_FRESH) continue;
    let lo = s, hi = s, T = d[s-1].h, ind = false;
    for (let j = s; j <= i; j++){ if (d[j].l < d[lo].l) lo = j; if (d[j].h > d[hi].h) hi = j; }
    for (let j = i; j >= s + 2; j--) if (d[j].l - d[j-2].h >= 0.1*a[i]){ c = j; break; }
    if (c < 0) continue;
    for (let j = Math.max(s - 40, 0); j < s; j++) if (d[j].h > T) T = d[j].h;
    const e = d[c].l, m = (d[c-2].h + e)/2, L = d[hi].h - d[lo].l;
    if (T <= e) continue;
    const h = picHit(d, i, e, d[lo].l - 0.25*a[i], T, [[p[0], p[1]], [lo, d[lo].l], [c, e], [i, d[i].c]], picSmcTouch(d, i, e));
    if (!h) continue;
    for (const q of piv2) if (q[2] === "L" && q[0] > i && q[1] > e) for (let j = q[0] + 1; j < n; j++) if (d[j].l < q[1]) ind = true;
    if (!out[0]) out[0] = h;
    if (!out[1] && ind) out[1] = h;
    if (!out[2] && m >= d[hi].h - 0.79*L && m <= d[hi].h - 0.62*L) out[2] = h;
    if (out[0] && out[1] && out[2]) break; }
  return out; }
function picSmcFake(d, a, piv){ const n = d.length;   // two swing lows, a close below the level, a close back above within 3 bars
  return picSmcLvl(d, a, piv, "L", (p, q, lvl) => { let b = -1, i = -1;
    for (let j = q[0] + 4; j < n; j++) if (d[j].c < lvl - 0.1*a[j]){ b = j; break; }
    if (b < 0) return null;
    for (let j = b + 1; j < Math.min(b + 4, n); j++) if (d[j].c > lvl){ i = j; break; }
    if (i < n - PIC_FRESH) return null;
    let lo = b, hi = p[0];
    for (let j = b; j <= i; j++) if (d[j].l < d[lo].l) lo = j;
    for (let j = p[0]; j <= q[0]; j++) if (d[j].h > d[hi].h) hi = j;
    const e = d[i].c;
    return d[hi].h > e ? picHit(d, i, e, d[lo].l - 0.25*a[i], d[hi].h, [[p[0], p[1]], [hi, d[hi].h], [q[0], q[1]], [lo, d[lo].l], [i, e]]) : null; }); }
function picSmcFlag(d, a, piv){ const n = d.length;   // base of 3-8 bars under two swing highs, then a close 0.5 ATR above the level
  for (let i = n - 1; i > n - PIC_FRESH - 1; i--){ let hi = i - 1, lo = i - 1, m = 0;
    for (let j = i - 1; j > i - 9; j--){ const th = d[j].h >= d[hi].h ? j : hi, tl = d[j].l <= d[lo].l ? j : lo;
      if (d[th].h - d[tl].l > 1.2*a[i-1]) break;
      hi = th; lo = tl; m = i - j; }
    if (m < 3) continue;
    const bh = d[hi].h, A = a[i-1], st = d[lo].l - 0.25*a[i];
    const h = picSmcLvl(d, a, piv, "H", (p, q, lvl) => q[0] < i - m && d[i].c > lvl + 0.5*a[i] && bh >= lvl - 0.5*A && bh <= lvl + 0.25*A
      ? picHit(d, i, bh, st, bh + 2*(bh - st), [[p[0], p[1]], [q[0], q[1]], [hi, bh], [lo, d[lo].l], [i, d[i].c]], picSmcTouch(d, i, bh)) : null);
    if (h) return h; }
  return null; }
function picSmcComp(d, a, piv, zz){ const n = d.length;   // lower highs and lows, shrinking down-legs, into a prior swing low
  for (let k = zz.length - 1; k > 4; k--){ const z = zz.slice(k - 5, k + 1), v = z.map(q => q[1]);
    if (z[5][2] !== "L" || !(v[0] > v[2] && v[2] > v[4] && v[1] > v[3] && v[3] > v[5] && v[0] - v[1] > v[2] - v[3] && v[2] - v[3] > v[4] - v[5])) continue;
    let i = -1, D = null, lo = z[0][0];
    for (let j = z[5][0] + 1; j < n; j++) if (d[j].c > v[4]){ i = j; break; }
    if (i < n - PIC_FRESH) continue;
    for (const q of piv) if (q[2] === "L" && q[0] < z[0][0] && Math.abs(q[1] - v[5]) <= a[z[5][0]]) D = q;
    if (!D) continue;
    for (let j = z[0][0]; j <= i; j++) if (d[j].l < d[lo].l) lo = j;
    const e = d[i].c, h = e < v[0] ? picHit(d, i, e, d[lo].l - 0.25*a[i], v[0], [D].concat(z, [[i, e]]).map(q => [q[0], q[1]])) : null;
    if (h) return h; }
  return null; }
function picSmcFind(d){
  if (!d || d.length < PIC_MIN) return [];
  const out = [];
  for (let inv = 0; inv < 2; inv++){ const x = inv ? picInvert(d) : d, a = cpAtr(x, 14), piv = cpFractal(x, 3), s = inv ? -1 : 1;
    picSmcModels(x, a, piv, cpFractal(x, 2)).concat([picSmcFake(x, a, piv), picSmcFlag(x, a, piv), picSmcComp(x, a, piv, cpZigzag(x, a.map(() => 0)))])
      .forEach((h, k) => { if (!h) return;
        const N = PIC_SMC_NAMES[k];
        out.push({id: "pic_" + PIC_SMC_IDS[k] + (inv ? "_short" : "_long"), name: [N[0] + (inv ? " (short)" : " (long)"), N[1] + (inv ? " (بيع)" : " (شراء)")],
          dir: inv ? "short" : "long", state: h.state, entry: s*h.entry, stop: s*h.stop, target: s*h.target, i: h.i, pts: h.pts.map(q => [q[0], s*q[1]])}); }); }
  out.sort((x, y) => y.i - x.i);   // stable: ties keep rule order, long before short
  return out; }
/* PICSMC-END */
