/* BPR-BEGIN Balanced Price Range (ICT), owner 2026-12-04: "two fair value gaps facing each other". A port of modules/bpr.py (same rules,
   same constants; tests/test_bpr_js_parity.py runs both on the same candles). D = [{o, h, l, c}]. -> [{i1, i2, side, lo, hi, state, t, b, plan}]
   FVG: bullish when low[i] > high[i-2], bearish when high[i] < low[i-2] (>= 0.10 ATR). BPR: an FVG, then within 20 bars an FVG of the other
   side overlapping it (>= 0.05 ATR); side = the newer gap; known at the close of the newer gap (no repaint). First wick into the zone =
   the test = the trade; a close beyond the far edge = broken. Plan: entry near edge, stop far edge -/+ 0.25 ATR(at formation), TP1 2R,
   TP2 = the extreme after formation if beyond TP1, else 3R. */
const BPR_K = {maxGap:20, minFvg:0.10, minOv:0.05, stopAtr:0.25, atrN:14};
function bprFind(D){
  const n = D.length, atr = [], tr = []; let s = 0;
  for (let i = 0; i < n; i++){ const k = D[i], t = i === 0 ? k.h - k.l : Math.max(k.h - k.l, Math.abs(k.h - D[i-1].c), Math.abs(k.l - D[i-1].c));
    tr.push(t); s += t; if (i >= BPR_K.atrN) s -= tr[i - BPR_K.atrN]; atr.push(i + 1 >= BPR_K.atrN ? s/BPR_K.atrN : null); }
  const G = [];
  for (let i = 2; i < n; i++){ const a = atr[i] || 0, h = D[i].h, l = D[i].l, h2 = D[i-2].h, l2 = D[i-2].l;
    if (l > h2 && l - h2 >= BPR_K.minFvg*a) G.push({i, side:1, lo:h2, hi:l});
    else if (h < l2 && l2 - h >= BPR_K.minFvg*a) G.push({i, side:-1, lo:h, hi:l2}); }
  const out = [], used = new Set();
  for (let j = 0; j < G.length; j++){ const g2 = G[j], a = atr[g2.i] || 0;
    for (let q = j - 1; q >= 0; q--){ const g1 = G[q];
      if (g2.i - g1.i > BPR_K.maxGap) break;
      if (g1.side === g2.side || used.has(g1.i)) continue;
      const lo = Math.max(g1.lo, g2.lo), hi = Math.min(g1.hi, g2.hi);
      if (hi - lo < Math.max(BPR_K.minOv*a, 1e-12)) continue;
      used.add(g1.i);
      const z = {i1:g1.i, i2:g2.i, side:g2.side, lo, hi, state:"fresh", t:null, b:null, plan:null}, bull = z.side > 0; let ext = D[g2.i].c;
      for (let k = g2.i + 1; k < n; k++){ const K = D[k];
        if (z.t === null && (bull ? K.l <= hi : K.h >= lo)){
          z.state = "tested"; z.t = k; const ak = atr[g2.i] || a, entry = bull ? hi : lo, stop = bull ? lo - BPR_K.stopAtr*ak : hi + BPR_K.stopAtr*ak, r = Math.abs(entry - stop);
          const tp1 = bull ? entry + 2*r : entry - 2*r, tp2 = (bull ? ext > tp1 : ext < tp1) ? ext : (bull ? entry + 3*r : entry - 3*r);
          z.plan = {entry, stop, tps:[tp1, tp2]}; }
        if (bull ? K.c < lo : K.c > hi){ z.state = "broken"; z.b = k; break; }
        if (z.t === null) ext = bull ? Math.max(ext, K.h) : Math.min(ext, K.l); }
      out.push(z); break; } }
  return out;
}
/* BPR-END */
Object.assign(CandleChart.prototype, {
  bprCalc(){ const d = this.data, n = d.length, k = n + "|" + (n ? d[n-1].t + "|" + d[n-1].c : "");
    if (!this._bpr || this._bpr.k !== k){ let z = []; try { z = bprFind(d); } catch(e){} this._bpr = {k, z}; } return this._bpr.z; },
  paintBpr(c, py, i0, i1){   // zones from formation to the test / break (fresh ones run to the right edge); the newest tested one shows its plan
    const Z = this.bprCalc(), n = this.data.length, PR = this.PR, F = v => typeof fmtP === "function" ? fmtP(v) : (+v).toFixed(2); if (!Z.length) return;
    const ms = this.secMs();
    c.save(); c.font = "bold 9px sans-serif"; c.textBaseline = "middle";
    Z.forEach(z => { const end = z.b != null ? z.b : z.t != null ? Math.min(n - 1, z.t + 6) : n - 1 + 3; if (end < i0 - 1 || z.i2 > i1 + 1) return;
      const x0 = this.x(z.i2), x1 = Math.min(PR, this.x(end) + this.bw/2), yT = py(z.hi), yB = py(z.lo), bull = z.side > 0, col = bull ? "#0ecb81" : "#f6465d";
      const A = z.state === "broken" ? .07 : z.state === "tested" ? .14 : .22;
      c.globalAlpha = A; c.fillStyle = col; c.fillRect(x0, yT, Math.max(2, x1 - x0), Math.max(2, yB - yT));
      c.globalAlpha = z.state === "broken" ? .35 : .9; c.strokeStyle = col; c.lineWidth = 1; c.setLineDash(z.state === "fresh" ? [] : [3,3]); c.strokeRect(x0 + .5, yT + .5, Math.max(2, x1 - x0), Math.max(2, yB - yT)); c.setLineDash([]);
      if (x1 - x0 > 26){ c.fillStyle = col; c.textAlign = "left";
        c.fillText("BPR " + (bull ? "▲" : "▼") + " " + (z.state === "fresh" ? Lg("waiting", "مستني") : z.state === "tested" ? Lg("tested", "اتلمس") : Lg("broken", "اتكسر")), x0 + 3, (yT + yB)/2); } });
    const L = Z.filter(z => z.plan && z.state === "tested" && z.t >= n - 30).pop();   // the newest live trade: its plan, small and to the right
    if (L){ const xs = this.x(L.t), xe = Math.min(PR, xs + 18*this.bw);
      [[L.plan.entry, "#4aa3ff", "BPR " + Lg("entry ", "دخول ") + F(L.plan.entry)], [L.plan.stop, "#f6465d", "SL " + F(L.plan.stop)], [L.plan.tps[0], "#0ecb81", "TP1 " + F(L.plan.tps[0])], [L.plan.tps[1], "#0ecb81", "TP2 " + F(L.plan.tps[1])]]
        .forEach(([v, col, t]) => { const y = py(v); c.globalAlpha = .85; c.strokeStyle = col; c.setLineDash([4,3]); c.beginPath(); c.moveTo(xs, y); c.lineTo(xe, y); c.stroke(); c.setLineDash([]); c.fillStyle = col; c.textAlign = "left"; c.fillText(t, Math.min(xe + 3, PR - 70), y); });
    }
    c.restore();
    // ledger (forward only): a BPR formed on one of the two newest CLOSED candles is a resting plan from the next candle (fill / no fill / ran away are measured)
    Z.forEach(z => { if (z.i2 < n - 3 || z.i2 > n - 2) return; const bull = z.side > 0;
      const P = this.bprPlanAt(z); if (!P) return;
      this.ledgerAdd && this.ledgerAdd({src:"bpr", sub:bull ? "bull" : "bear", tBar:this.data[z.i2].t, ms, dir:bull ? "long" : "short", entry:P.entry, sl:P.stop, tps:P.tps,
        why:["BPR " + (bull ? "bull" : "bear") + " " + F(z.lo) + "-" + F(z.hi)]}); });
  },
  bprPlanAt(z){   // the plan as known AT formation (TP2 = 3R: the move after formation is not known yet) - same rule as modules/signal_ledger.record_bpr
    const d = this.data; if (!d[z.i2]) return null; const rows = d.slice(Math.max(0, z.i2 - 13), z.i2 + 1); if (rows.length < 14) return null;
    let s = 0; for (let i = 0; i < rows.length; i++){ const k = rows[i], pc = i ? rows[i-1].c : (d[Math.max(0, z.i2 - 14)] || k).c; s += Math.max(k.h - k.l, Math.abs(k.h - pc), Math.abs(k.l - pc)); }
    const a = s/14, bull = z.side > 0, entry = bull ? z.hi : z.lo, stop = bull ? z.lo - BPR_K.stopAtr*a : z.hi + BPR_K.stopAtr*a, r = Math.abs(entry - stop);
    return {entry, stop, tps:[bull ? entry + 2*r : entry - 2*r, bull ? entry + 3*r : entry - 3*r]}; }
});
