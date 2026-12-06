/* BPR-BEGIN Balanced Price Range (ICT) as a full method - a port of modules/bpr.py (same rules, same constants; tests/test_bpr_js_parity.py
   runs both on the same candles). D = [{o, h, l, c}]. Rules in docs/BPR.md:
   zones: kind "fvg" = an FVG, then within 20 bars an FVG of the other side overlapping it; kind "ifvg" = the same with two INVERTED gaps
   (a gap whose far edge was closed through flips its role). Side = the newer leg; known at its close (no repaint). First wick into the zone
   = the test = the trade; a close beyond the far edge = broken.
   dimensions (bars <= formation only): liquidity sweep before +2, displacement candle +1, discount / premium +1, zone >= 0.3 ATR +1,
   higher timeframe bias with +2 / against -2, inside a higher-timeframe zone of the same side +2. Grade A+ >= 7, A >= 5, B >= 3, else C.
   plan (at formation): entry near edge or middle (CE), stop far edge -/+ 0.25 ATR, TP1 2R, TP2 = draw on liquidity (extreme of the 50 bars
   before formation) if beyond TP1, else 3R. Ready = still fresh and the entry within 1.5 ATR of the last close. */
const BPR_K = {maxGap:20, invBars:50, minFvg:0.10, minOv:0.05, stopAtr:0.25, atrN:14, sweepLb:20, dispAtr:1.0, pdLb:50, liqLb:50, nearAtr:1.5, emaN:50};
const BPR_HTF = {"1m":"15m", "3m":"15m", "5m":"1H", "15m":"4H", "30m":"4H", "1H":"4H", "2H":"1D", "4H":"1D", "1D":"1W"};
const BPR_GRADES = [[7, "A+"], [5, "A"], [3, "B"]], BPR_ORD = {"A+":0, "A":1, "B":2, "C":3};
function bprAtr(D){ const atr = [], tr = []; let s = 0;
  for (let i = 0; i < D.length; i++){ const k = D[i], t = i === 0 ? k.h - k.l : Math.max(k.h - k.l, Math.abs(k.h - D[i-1].c), Math.abs(k.l - D[i-1].c));
    tr.push(t); s += t; if (i >= BPR_K.atrN) s -= tr[i - BPR_K.atrN]; atr.push(i + 1 >= BPR_K.atrN ? s/BPR_K.atrN : null); }
  return atr; }
function bprFvgs(D, atr){ const G = [];
  for (let i = 2; i < D.length; i++){ const a = atr[i] || 0, h = D[i].h, l = D[i].l, h2 = D[i-2].h, l2 = D[i-2].l;
    if (l > h2 && l - h2 >= BPR_K.minFvg*a) G.push({i, side:1, lo:h2, hi:l});
    else if (h < l2 && l2 - h >= BPR_K.minFvg*a) G.push({i, side:-1, lo:h, hi:l2}); }
  return G; }
function bprIfvgs(G, D){ const out = [], n = D.length;
  G.forEach(g => { for (let k = g.i + 1; k < Math.min(n, g.i + 1 + BPR_K.invBars); k++){ if (g.side > 0 ? D[k].c < g.lo : D[k].c > g.hi){ out.push({i:k, side:-g.side, lo:g.lo, hi:g.hi, src:g.i}); break; } } });
  out.sort((a, b) => (a.i - b.i) || (a.src - b.src)); return out; }
function bprPlan(z, D, atr, mode){ const i2 = z.i2, a = atr[i2] || 0, bull = z.side > 0, mid = (z.lo + z.hi)/2;
  const entry = mode === "ce" ? mid : (bull ? z.hi : z.lo), stop = bull ? z.lo - BPR_K.stopAtr*a : z.hi + BPR_K.stopAtr*a, r = Math.abs(entry - stop);
  const tp1 = bull ? entry + 2*r : entry - 2*r; let liq = null;
  for (let k = Math.max(0, i2 - BPR_K.liqLb); k < i2; k++){ const v = bull ? D[k].h : D[k].l; if (liq === null || (bull ? v > liq : v < liq)) liq = v; }
  const tp2 = liq !== null && (bull ? liq > tp1 : liq < tp1) ? liq : (bull ? entry + 3*r : entry - 3*r);
  return {entry, stop, tps:[tp1, tp2], mode:mode || "edge"}; }
function bprFind(D, kind){
  const n = D.length, atr = bprAtr(D); let G = bprFvgs(D, atr); if (kind === "ifvg") G = bprIfvgs(G, D);
  const out = [], used = new Set();
  for (let j = 0; j < G.length; j++){ const g2 = G[j], a = atr[g2.i] || 0;
    for (let q = j - 1; q >= 0; q--){ const g1 = G[q], key = g1.i + "|" + (g1.src === undefined ? -1 : g1.src);
      if (g2.i - g1.i > BPR_K.maxGap) break;
      if (g1.side === g2.side || used.has(key) || g1.i === g2.i) continue;
      const lo = Math.max(g1.lo, g2.lo), hi = Math.min(g1.hi, g2.hi);
      if (hi - lo < Math.max(BPR_K.minOv*a, 1e-12)) continue;
      used.add(key);
      const z = {kind:kind || "fvg", i1:g1.i, i2:g2.i, side:g2.side, lo, hi, state:"fresh", t:null, b:null, plan:null}, bull = z.side > 0;
      for (let k = g2.i + 1; k < n; k++){ const K = D[k];
        if (z.t === null && (bull ? K.l <= hi : K.h >= lo)){ z.state = "tested"; z.t = k; z.plan = bprPlan(z, D, atr, "edge"); }
        if (bull ? K.c < lo : K.c > hi){ z.state = "broken"; z.b = k; break; } }
      out.push(z); break; } }
  return out; }
function bprEma(c){ const out = [], k = 2/(BPR_K.emaN + 1); let e = null; c.forEach(x => { e = e === null ? x : x*k + e*(1 - k); out.push(e); }); return out; }
function bprHtf(D){   // the higher timeframe: bias (close vs EMA 50 and its 5-bar slope) + live zones (FVGs never closed through, BPRs not broken)
  const n = D.length; if (n < BPR_K.emaN + 6) return {bias:0, zones:[]};
  const c = D.map(k => k.c), e = bprEma(c), bias = c[n-1] > e[n-1] && e[n-1] > e[n-6] ? 1 : c[n-1] < e[n-1] && e[n-1] < e[n-6] ? -1 : 0;
  const atr = bprAtr(D), zones = [];
  bprFvgs(D, atr).forEach(g => { let alive = true; for (let k = g.i + 1; k < n; k++){ if (g.side > 0 ? c[k] < g.lo : c[k] > g.hi){ alive = false; break; } } if (alive) zones.push({side:g.side, lo:g.lo, hi:g.hi, what:"fvg"}); });
  bprFind(D, "fvg").forEach(z => { if (z.state !== "broken") zones.push({side:z.side, lo:z.lo, hi:z.hi, what:"bpr"}); });
  return {bias, zones}; }
function bprFeatures(z, D, atr, htf){
  const i1 = z.i1, i2 = z.i2, bull = z.side > 0, a = atr[i2] || 1e-12; let pts = 0; const why = [];
  const w0 = Math.max(0, i1 - 3), p0 = Math.max(0, w0 - BPR_K.sweepLb);
  if (w0 > p0){ let pl = Infinity, ph = -Infinity, wl = Infinity, wh = -Infinity;
    for (let k = p0; k < w0; k++){ pl = Math.min(pl, D[k].l); ph = Math.max(ph, D[k].h); }
    for (let k = w0; k <= i2; k++){ wl = Math.min(wl, D[k].l); wh = Math.max(wh, D[k].h); }
    if (bull && wl < pl){ pts += 2; why.push(["swept sell-side liquidity first", "سحب سيولة تحت قاع سابق قبلها"]); }
    if (!bull && wh > ph){ pts += 2; why.push(["swept buy-side liquidity first", "سحب سيولة فوق قمة سابقة قبلها"]); } }
  if (i2 >= 1 && Math.abs(D[i2-1].c - D[i2-1].o) >= BPR_K.dispAtr*a){ pts += 1; why.push(["displacement candle", "شمعة اندفاع قوية"]); }
  let top = -Infinity, bot = Infinity; for (let k = Math.max(0, i2 - BPR_K.pdLb + 1); k <= i2; k++){ top = Math.max(top, D[k].h); bot = Math.min(bot, D[k].l); }
  const mid = (z.lo + z.hi)/2;
  if (bull && mid < (top + bot)/2){ pts += 1; why.push(["in discount", "في منطقة خصم (رخيصة)"]); }
  if (!bull && mid > (top + bot)/2){ pts += 1; why.push(["in premium", "في منطقة بريميوم (غالية)"]); }
  if (z.hi - z.lo >= 0.3*a){ pts += 1; why.push(["solid zone size", "مقاس المنطقة كويس"]); }
  if (htf){
    if (htf.bias === z.side){ pts += 2; why.push(["higher timeframe trend agrees", "اتجاه الفريم الأكبر معاها"]); }
    else if (htf.bias === -z.side){ pts -= 2; why.push(["AGAINST the higher timeframe trend", "ضد اتجاه الفريم الأكبر"]); }
    if (htf.zones.some(x => x.side === z.side && x.lo <= mid && mid <= x.hi)){ pts += 2; why.push(["inside a higher-timeframe zone", "جوه منطقة على الفريم الأكبر"]); } }
  const g = BPR_GRADES.find(([p]) => pts >= p);
  return {points:pts, grade:g ? g[1] : "C", why_en:why.map(w => w[0]), why_ar:why.map(w => w[1])}; }
function bprReady(D, tf, htf, mode, minGrade){   // fresh zones of both kinds near price, graded with the higher timeframe; best grade first, then newest
  const n = D.length; if (n < 30) return [];
  const atr = bprAtr(D), out = [], lim = BPR_ORD[minGrade || "B"] === undefined ? 2 : BPR_ORD[minGrade || "B"];
  ["fvg", "ifvg"].forEach(kind => bprFind(D, kind).forEach(z => { if (z.state !== "fresh") return;
    const f = bprFeatures(z, D, atr, htf); if (BPR_ORD[f.grade] > lim) return;
    const p = bprPlan(z, D, atr, mode), dist = Math.abs(D[n-1].c - p.entry)/(atr[n-1] || 1e-12); if (dist > BPR_K.nearAtr) return;
    out.push({tf, htf:BPR_HTF[tf] || null, kind, side:z.side, lo:z.lo, hi:z.hi, plan:p, grade:f.grade, points:f.points, why_ar:f.why_ar, why_en:f.why_en, dist_atr:dist, i2:z.i2}); }));
  out.sort((a, b) => (BPR_ORD[a.grade] - BPR_ORD[b.grade]) || (b.i2 - a.i2)); return out; }
/* BPR-END */
const BPR_HTF_CACHE = {};
Object.assign(CandleChart.prototype, {
  bprOpt(){ return Object.assign({ifvg:1, mode:"edge", min:"B", tbl:1}, this.st.bpr || {}); },
  bprHtfCtx(){   // the higher timeframe's context, fetched once per symbol / frame every 5 min (shared by all charts); null while loading
    const H = BPR_HTF[this.tf]; if (!H || !this.sym || typeof candlesTf !== "function") return null; const k = this.sym + "|" + H, e = BPR_HTF_CACHE[k];
    if (!e || (!e.busy && Date.now() - e.t > 300000)){ BPR_HTF_CACHE[k] = {t:Date.now(), v:e ? e.v : null, busy:true};
      candlesTf(this.sym, H, true, 300).then(rows => { BPR_HTF_CACHE[k] = {t:Date.now(), v:rows && rows.length ? bprHtf(rows) : null, busy:false}; this.draw(); })
        .catch(() => { BPR_HTF_CACHE[k] = {t:Date.now(), v:e ? e.v : null, busy:false}; }); }
    return BPR_HTF_CACHE[k] && BPR_HTF_CACHE[k].v; },
  bprCalc(){ const d = this.data, n = d.length, O = this.bprOpt(), hx = this.bprHtfCtx(), k = n + "|" + (n ? d[n-1].t + "|" + d[n-1].c : "") + "|" + O.ifvg + "|" + O.mode + "|" + O.min + "|" + (hx ? hx.bias + ":" + hx.zones.length : "-");
    if (!this._bpr || this._bpr.k !== k){ let z = [], ready = [];
      try { const atr = bprAtr(d); (O.ifvg ? ["fvg", "ifvg"] : ["fvg"]).forEach(kind => bprFind(d, kind).forEach(x => { x.f = bprFeatures(x, d, atr, hx); z.push(x); }));
        ready = bprReady(d, this.tf, hx, O.mode, O.min).filter(r => O.ifvg || r.kind === "fvg"); } catch(e){}
      this._bpr = {k, z, ready, hx}; }
    return this._bpr.z; },
  paintBpr(c, py, i0, i1){   // zones (grade on the fresh ones), the newest tested zone's plan, and a table of READY trades with the higher timeframe
    const Z = this.bprCalc(), n = this.data.length, PR = this.PR, O = this.bprOpt(), F = v => typeof fmtP === "function" ? fmtP(v) : (+v).toFixed(2); if (!n) return;
    const ms = this.secMs(), B = this._bpr;
    c.save(); c.font = "bold 9px sans-serif"; c.textBaseline = "middle";
    Z.forEach(z => { const end = z.b != null ? z.b : z.t != null ? Math.min(n - 1, z.t + 6) : n - 1 + 3; if (end < i0 - 1 || z.i2 > i1 + 1) return;
      const x0 = this.x(z.i2), x1 = Math.min(PR, this.x(end) + this.bw/2), yT = py(z.hi), yB = py(z.lo), bull = z.side > 0, col = bull ? "#0ecb81" : "#f6465d";
      const A = z.state === "broken" ? .07 : z.state === "tested" ? .14 : .22;
      c.globalAlpha = A; c.fillStyle = col; c.fillRect(x0, yT, Math.max(2, x1 - x0), Math.max(2, yB - yT));
      c.globalAlpha = z.state === "broken" ? .35 : .9; c.strokeStyle = col; c.lineWidth = 1; c.setLineDash(z.state === "fresh" ? [] : [3,3]); c.strokeRect(x0 + .5, yT + .5, Math.max(2, x1 - x0), Math.max(2, yB - yT)); c.setLineDash([]);
      if (x1 - x0 > 26){ c.fillStyle = col; c.textAlign = "left";
        c.fillText((z.kind === "ifvg" ? "IBPR " : "BPR ") + (bull ? "▲" : "▼") + " " + (z.state === "fresh" ? (z.f ? z.f.grade + " · " : "") + Lg("waiting", "مستني") : z.state === "tested" ? Lg("tested", "اتلمس") : Lg("broken", "اتكسر")), x0 + 3, (yT + yB)/2); } });
    const L = Z.filter(z => z.plan && z.state === "tested" && z.t >= n - 30).sort((a, b) => a.t - b.t).pop();   // the newest live trade: its plan
    if (L){ const xs = this.x(L.t), xe = Math.min(PR, xs + 18*this.bw);
      [[L.plan.entry, "#4aa3ff", "BPR " + Lg("entry ", "دخول ") + F(L.plan.entry)], [L.plan.stop, "#f6465d", "SL " + F(L.plan.stop)], [L.plan.tps[0], "#0ecb81", "TP1 " + F(L.plan.tps[0])], [L.plan.tps[1], "#0ecb81", "TP2 " + F(L.plan.tps[1])]]
        .forEach(([v, col, t]) => { const y = py(v); c.globalAlpha = .85; c.strokeStyle = col; c.setLineDash([4,3]); c.beginPath(); c.moveTo(xs, y); c.lineTo(xe, y); c.stroke(); c.setLineDash([]); c.fillStyle = col; c.textAlign = "left"; c.fillText(t, Math.min(xe + 3, PR - 70), y); }); }
    if (+O.tbl && B && B.ready.length && this.infoOpen !== false){   // READY trades table, top left under the notes
      const R = B.ready.slice(0, 3), hx = B.hx, H = BPR_HTF[this.tf] || "-", x = 56, w = Math.min(PR - x - 8, 260), lh = 12; let y = 46;
      c.globalAlpha = .88; c.fillStyle = "rgba(11,14,17,.86)"; c.fillRect(x, y - 9, w, lh*(2*R.length + 1) + 6); c.globalAlpha = 1; c.textAlign = "left"; c.font = "bold 10px sans-serif"; c.fillStyle = "#f0b90b";
      c.fillText(Lg("BPR ready trades · ", "صفقات BPR جاهزة · ") + this.tf + " → " + H + (hx ? (hx.bias > 0 ? " ▲" : hx.bias < 0 ? " ▼" : " –") : Lg(" (loading)", " (بيحمّل)")), x + 5, y); c.font = "10px ui-monospace,Menlo,Consolas,monospace";
      R.forEach((r, j) => { const yy = y + lh*(2*j + 1); c.fillStyle = r.side > 0 ? "#0ecb81" : "#f6465d";   // two short lines per trade so a narrow chart shows it whole
        c.fillText(r.grade + " " + (r.side > 0 ? "▲" : "▼") + " " + (r.kind === "ifvg" ? "IBPR" : "BPR") + "  " + Lg("entry ", "دخول ") + F(r.plan.entry) + "  SL " + F(r.plan.stop), x + 5, yy);
        c.fillStyle = "#b7bdc6"; c.fillText("   TP1 " + F(r.plan.tps[0]) + "  TP2 " + F(r.plan.tps[1]), x + 5, yy + lh); }); }
    c.restore();
    // ledger (forward only): a BPR formed on one of the two newest CLOSED candles = a resting plan from the next candle, sub "<grade> <kind>"
    Z.forEach(z => { if (z.i2 < n - 3 || z.i2 > n - 2 || !this.ledgerAdd) return; const bull = z.side > 0, P = bprPlan(z, this.data, bprAtr(this.data), "edge"), f = z.f || {};
      this.ledgerAdd({src:"bpr", sub:(f.grade || "C") + " " + z.kind, tBar:this.data[z.i2].t, ms, dir:bull ? "long" : "short", entry:P.entry, sl:P.stop, tps:P.tps, why:f.why_en || []}); });
  }
});
