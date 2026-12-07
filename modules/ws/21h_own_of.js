/* OOF-BEGIN Own order flow - a port of modules/own_orderflow.py (same rules, same defaults; tests/test_own_orderflow_js_parity.py runs both
   on the same inputs). DESCRIPTIVE ONLY: no entry, no size, no orders, no ledger plans. Strength = a historical percentile / a share of volume,
   never a probability or a win rate.
   trades T = [{ts (seconds), price, size, side "buy"|"sell"}]; candles D = [{o, h, l, c, v}].
   oofVolumeProfile: executed volume + signed delta per tick bin, POC (lowest price wins a tie), "big" bins >= big_mult x median bin.
   oofAbsorption: non-overlapping windows of window_s seconds with >= min_prints prints, range <= range_pct %, one tick level >= vol_mult x the
     median level; side = bullish (sells hit it and price held), bearish (buys hit it and price held), else unclear.
   oofOrderBlocks: an impulse candle (body >= impulse_atr x ATR(atr_n), close beyond the prior break_n range) -> the last strictly opposite candle
     within 5 bars before it = the zone; strength = mean of the volume and displacement percentiles over the last rank_n bars; mitigated = any
     later close back into the zone (retrospective).
   oofNearest: the closest level at least min_atr x ATR away in the asked direction, with its distance in ATR. */
const OOF_K = {bigMult:3, winS:60, volMult:3, rangePct:0.05, minPrints:4, atrN:14, impulseAtr:1.5, breakN:10, rankN:100, minAtr:0.5};
function oofMedian(a){ const s = a.slice().sort((x, y) => x - y), n = s.length; return n ? (n % 2 ? s[(n-1)/2] : (s[n/2-1] + s[n/2])/2) : NaN; }
function oofBin(p, tick){ return Math.floor(p/tick + 0.5)*tick; }
function oofClean(T){ return (T || []).map((x, i) => ({ts:+x.ts, price:+x.price, size:+x.size, side:String(x.side).toLowerCase(), _i:i}))
  .filter(x => isFinite(x.ts) && isFinite(x.price) && isFinite(x.size) && x.price > 0 && x.size > 0 && (x.side === "buy" || x.side === "sell"))
  .sort((a, b) => (a.ts - b.ts) || (a._i - b._i)); }
function oofVolumeProfile(T, tick, bigMult){ bigMult = bigMult == null ? OOF_K.bigMult : bigMult;
  if (!(tick > 0) || !(bigMult > 0)) throw new Error("tick and big_mult must be finite positive numbers");
  const t = oofClean(T); if (!t.length) return {poc:null, total:0, bins:[], big:[]};
  const M = new Map(); t.forEach(x => { const p = oofBin(x.price, tick), o = M.get(p) || (M.set(p, {vol:0, delta:0}), M.get(p)); o.vol += x.size; o.delta += x.side === "buy" ? x.size : -x.size; });
  const ks = [...M.keys()].sort((a, b) => a - b), med = oofMedian(ks.map(k => M.get(k).vol).filter(v => v > 0));
  let poc = ks[0], tot = 0; const bins = ks.map(k => { const o = M.get(k); tot += o.vol; if (o.vol > M.get(poc).vol) poc = k; return {price:k, vol:o.vol, delta:o.delta, big:o.vol >= bigMult*med}; });
  return {poc, total:tot, bins, big:bins.filter(b => b.big)}; }
function oofAbsorption(T, o){ o = Object.assign({windowS:OOF_K.winS, volMult:OOF_K.volMult, rangePct:OOF_K.rangePct, minPrints:OOF_K.minPrints, tick:0.01}, o || {});
  if (!(o.windowS > 0) || !(o.volMult > 0) || !(o.rangePct > 0) || !(o.tick > 0)) throw new Error("absorption parameters must be finite positive numbers");
  if (!Number.isInteger(o.minPrints) || o.minPrints < 1) throw new Error("min_prints must be a positive integer");
  const t = oofClean(T), W = new Map(), out = [];
  t.forEach(x => { const b = Math.floor(x.ts/o.windowS); (W.get(b) || (W.set(b, []), W.get(b))).push(x); });
  [...W.keys()].sort((a, b) => a - b).forEach(b => { const w = W.get(b); if (w.length < o.minPrints) return;
    let hi = -Infinity, lo = Infinity; w.forEach(x => { if (x.price > hi) hi = x.price; if (x.price < lo) lo = x.price; });
    const mid = (hi + lo)/2; if (mid <= 0 || (hi - lo)/mid*100 > o.rangePct) return;
    const L = new Map(); w.forEach(x => { const p = oofBin(x.price, o.tick), e = L.get(p) || (L.set(p, {v:0, b:0, s:0}), L.get(p)); e.v += x.size; if (x.side === "buy") e.b += x.size; else e.s += x.size; });
    const ks = [...L.keys()].sort((a, c) => a - c); let lv = ks[0]; ks.forEach(k => { if (L.get(k).v > L.get(lv).v) lv = k; });
    const mx = L.get(lv).v, med = oofMedian(ks.map(k => L.get(k).v)); if (!(mx > 0) || !(med > 0) || mx < o.volMult*med) return;
    const at = L.get(lv), tot = w.reduce((s, x) => s + x.size, 0), first = w[0].price, last = w[w.length-1].price;
    const side = at.s > at.b && last >= first ? "bullish" : at.b > at.s && last <= first ? "bearish" : "unclear";
    out.push({ts:b*o.windowS, level:lv, strength_pct:tot > 0 ? Math.round(10000*mx/tot)/100 : 0, ratio_vs_median:Math.round(100*mx/med)/100, side,
      range_pct:Math.round((hi - lo)/mid*100*1e4)/1e4, prints:w.length}); });
  return out; }
function oofAtr(D, n){ const tr = D.map((k, i) => i === 0 ? k.h - k.l : Math.max(k.h - k.l, Math.abs(k.h - D[i-1].c), Math.abs(k.l - D[i-1].c)));
  return tr.map((_, i) => { if (i + 1 < n) return NaN; let s = 0; for (let j = i - n + 1; j <= i; j++) s += tr[j]; return s/n; }); }
function oofPctRank(H, v){ const a = H.filter(x => isFinite(x)); if (!a.length) return 50; let c = 0; a.forEach(x => { if (x <= v) c++; }); return 100*c/a.length; }
function oofOrderBlocks(D, o){ o = Object.assign({atrN:OOF_K.atrN, impulseAtr:OOF_K.impulseAtr, breakN:OOF_K.breakN, rankN:OOF_K.rankN}, o || {});
  const n = D.length, out = []; if (n < Math.max(o.atrN, o.breakN) + 2) return out;
  const atr = oofAtr(D, o.atrN), body = D.map(k => Math.abs(k.c - k.o)), ab = body.map((b, i) => b/atr[i]);
  const lastOpp = (i, bear) => { for (let j = i - 1; j > Math.max(-1, i - 6); j--){ const k = D[j]; if (bear ? k.c < k.o : k.c > k.o) return j; } return null; };
  for (let i = Math.max(o.atrN, o.breakN) + 1; i < n; i++){ const a = atr[i]; if (!isFinite(a) || a <= 0) continue;
    let ph = -Infinity, pl = Infinity; for (let j = i - o.breakN; j < i; j++){ if (D[j].h > ph) ph = D[j].h; if (D[j].l < pl) pl = D[j].l; }
    const k = D[i]; if (body[i] < o.impulseAtr*a) continue; let side = null, ob = null;
    if (k.c > k.o && k.c > ph){ side = "bullish"; ob = lastOpp(i, true); } else if (k.c < k.o && k.c < pl){ side = "bearish"; ob = lastOpp(i, false); } else continue;
    if (ob === null) continue; const r0 = Math.max(0, i - o.rankN);
    const vr = oofPctRank(D.slice(r0, i).map(x => +x.v), +D[i].v), dr = oofPctRank(ab.slice(r0, i), body[i]/a), zh = D[ob].h, zl = D[ob].l;
    let mit = false; for (let j = i + 1; j < n; j++){ const c = D[j].c; if (side === "bullish" ? c <= zh : c >= zl){ mit = true; break; } }
    out.push({ts_index:ob, impulse_index:i, side, zone_high:zh, zone_low:zl, strength_pct:Math.round((vr + dr)/2*10)/10, mitigated:mit}); }
  return out; }
function oofNearest(price, dir, levels, atr, minAtr){ minAtr = minAtr == null ? OOF_K.minAtr : minAtr;
  if (!(atr > 0) || !isFinite(atr)) throw new Error("atr must be a finite positive number");
  if (dir !== "up" && dir !== "down") throw new Error("direction must be 'up' or 'down'");
  const c = (levels || []).map(Number).filter(isFinite).filter(l => dir === "up" ? l - price >= minAtr*atr : price - l >= minAtr*atr);
  if (!c.length) return null; let best = c[0]; c.forEach(l => { if (Math.abs(l - price) < Math.abs(best - price)) best = l; });
  return {level:best, distance_atr:Math.round(Math.abs(best - price)/atr*100)/100}; }
/* OOF-END */
Object.assign(CandleChart.prototype, {
  oofAny(){ return this.oobOn || this.olvOn || this.ovpOn || this.oabOn; },
  oofCalc(){   // cached per last candle + print count; ticks for the profile = ATR / 10 rounded to a 1-2-5 step (display bins only)
    const d = this.data, n = d.length, P = this.flowT || [], k = n + "|" + (n ? d[n-1].t + "|" + d[n-1].c : "") + "|" + P.length + "|" + (P.length ? P[P.length-1].t : "");
    if (this._oof && this._oof.k === k) return this._oof;
    const R = {k, ob:[], atr:NaN, tick:NaN, vp:null, ab:[], up:null, dn:null, price:n ? d[n-1].c : NaN};
    try { const D = d.map(x => ({o:x.o, h:x.h, l:x.l, c:x.c, v:+x.v || 0})), A = oofAtr(D, OOF_K.atrN); R.atr = A[n-1]; R.ob = oofOrderBlocks(D);
      if (isFinite(R.atr) && R.atr > 0){ const raw = R.atr/10, e = Math.pow(10, Math.floor(Math.log10(raw))), m = raw/e; R.tick = (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10)*e;
        const t0 = n ? d[0].t : 0, T = P.filter(x => x.t >= t0).map(x => ({ts:x.t/1000, price:x.p, size:x.q, side:x.side}));
        if (T.length){ R.vp = oofVolumeProfile(T, R.tick); R.ab = oofAbsorption(T, {tick:R.tick}); }
        const lv = []; R.ob.filter(z => !z.mitigated).forEach(z => lv.push(z.zone_high, z.zone_low)); if (R.vp && R.vp.poc != null) lv.push(R.vp.poc);
        R.up = oofNearest(R.price, "up", lv, R.atr); R.dn = oofNearest(R.price, "down", lv, R.atr); } } catch(e){}
    return (this._oof = R); },
  paintOof(c, py, i0, i1){   // order blocks, nearest levels, own profile, absorption marks, and a small read-out panel. Draws only: nothing is traded.
    const n = this.data.length; if (!n) return; const R = this.oofCalc(), PR = this.PR, F = v => typeof fmtP === "function" ? fmtP(v) : (+v).toFixed(2);
    c.save(); c.font = "bold 9px sans-serif"; c.textBaseline = "middle"; c.textAlign = "left";
    if (this.oobOn) R.ob.slice(-12).forEach(z => { if (z.ts_index > i1 + 1) return; const bull = z.side === "bullish", col = bull ? "#0ecb81" : "#f6465d";
      const x0 = this.x(z.ts_index), x1 = Math.min(PR, this.x(n - 1) + this.bw*3), yT = py(z.zone_high), yB = py(z.zone_low); if (x1 < 0) return;
      c.globalAlpha = z.mitigated ? .06 : .16; c.fillStyle = col; c.fillRect(x0, yT, Math.max(2, x1 - x0), Math.max(2, yB - yT));
      c.globalAlpha = z.mitigated ? .4 : .9; c.strokeStyle = col; c.lineWidth = 1; c.setLineDash(z.mitigated ? [3,3] : []); c.strokeRect(x0 + .5, yT + .5, Math.max(2, x1 - x0), Math.max(2, yB - yT)); c.setLineDash([]);
      c.fillStyle = col; c.fillText("OB " + (bull ? "▲ " : "▼ ") + z.strength_pct + "% · " + (z.mitigated ? Lg("mitigated", "اتعالج") : Lg("fresh", "لسه")), Math.max(2, x0) + 3, yT + 7); });
    if (this.ovpOn && R.vp && R.vp.bins.length){ const mx = Math.max(...R.vp.bins.map(b => b.vol)), W = 70, bh = Math.max(1, Math.abs(py(0) - py(R.tick)) - 1);
      R.vp.bins.forEach(b => { const w = b.vol/mx*W, y = py(b.price); c.globalAlpha = b.big ? .6 : .3; c.fillStyle = b.delta >= 0 ? "#0ecb81" : "#f6465d"; c.fillRect(PR - w, y - bh/2, w, bh); });
      const y = py(R.vp.poc); c.globalAlpha = .9; c.strokeStyle = "#f0b90b"; c.setLineDash([2,2]); c.beginPath(); c.moveTo(PR - W - 10, y); c.lineTo(PR, y); c.stroke(); c.setLineDash([]);
      c.fillStyle = "#f0b90b"; c.textAlign = "right"; c.fillText("POC " + F(R.vp.poc), PR - W - 12, y); c.textAlign = "left"; }
    if (this.oabOn && R.ab.length){ const d = this.data;
      R.ab.slice(-20).forEach(e => { const ms = e.ts*1000; let i = n - 1; while (i > 0 && d[i].t > ms) i--; if (i < i0 - 1 || i > i1 + 1) return;
        const x = this.x(i), y = py(e.level), col = e.side === "bullish" ? "#0ecb81" : e.side === "bearish" ? "#f6465d" : "#b7bdc6";
        c.globalAlpha = .95; c.strokeStyle = col; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, 5, 0, 2*Math.PI); c.stroke(); c.beginPath(); c.moveTo(x - 3.5, y - 3.5); c.lineTo(x + 3.5, y + 3.5); c.moveTo(x + 3.5, y - 3.5); c.lineTo(x - 3.5, y + 3.5); c.stroke();
        c.fillStyle = col; c.fillText(e.strength_pct + "%", x + 7, y); }); }
    if (this.olvOn) [[R.up, "↑"], [R.dn, "↓"]].forEach(([t, a]) => { if (!t) return; const y = py(t.level), xs = Math.max(0, PR - 220);
      c.globalAlpha = .9; c.strokeStyle = "#4aa3ff"; c.setLineDash([5,3]); c.beginPath(); c.moveTo(xs, y); c.lineTo(PR, y); c.stroke(); c.setLineDash([]);
      c.fillStyle = "#4aa3ff"; c.fillText(a + " " + F(t.level) + " · " + t.distance_atr + " ATR", xs + 2, y - 7); });
    // read-out panel (top right): descriptive only; folded away by the chart's ▴ arrow (infoOpen)
    if (this.infoOpen === false){ c.restore(); return; }
    const L = [], ob = R.ob.slice(-3).reverse();
    L.push(["#f0b90b", Lg("Own order flow · descriptive, NOT a trade signal", "أوردر فلو خاص · وصفي، مش إشارة تداول")]);
    if (this.oobOn || this.olvOn){ if (!ob.length) L.push(["#b7bdc6", Lg("No order block in these candles", "مفيش أوردر بلوك في الشموع دي")]);
      ob.forEach(z => L.push([z.side === "bullish" ? "#0ecb81" : "#f6465d", "OB " + (z.side === "bullish" ? "▲ " : "▼ ") + F(z.zone_low) + " – " + F(z.zone_high) + " · " + Lg("strength ", "القوة ") + z.strength_pct + "% · " + (z.mitigated ? Lg("mitigated", "اتعالج") : Lg("not mitigated", "متعالجش"))])); }
    if (this.olvOn){ L.push(["#4aa3ff", Lg("Nearest above: ", "أقرب فوق: ") + (R.up ? F(R.up.level) + " (" + R.up.distance_atr + " ATR)" : "–")]);
      L.push(["#4aa3ff", Lg("Nearest below: ", "أقرب تحت: ") + (R.dn ? F(R.dn.level) + " (" + R.dn.distance_atr + " ATR)" : "–")]); }
    if (this.ovpOn || this.oabOn) L.push(["#b7bdc6", R.vp ? "POC " + F(R.vp.poc) + " · " + Lg("absorption marks: ", "علامات امتصاص: ") + R.ab.length : Lg("No live prints yet (needs the trade feed)", "لسه مفيش صفقات لايف (محتاج فيد الصفقات)")]);
    c.font = "10px ui-monospace,Menlo,Consolas,monospace"; const w = Math.min(PR - 8, 10 + Math.max(...L.map(([, t]) => c.measureText(t).width))), x = PR - w - 4, lh = 12, y = 46;
    c.globalAlpha = .88; c.fillStyle = "rgba(11,14,17,.86)"; c.fillRect(x, y - 9, w, lh*L.length + 6); c.globalAlpha = 1; L.forEach(([col, t], j) => { c.fillStyle = col; c.fillText(t, x + 5, y + j*lh); });
    c.restore(); }
});
/* BOX-FOLD (owner 2026-12-06): the chart's ▴ / ▾ arrow (infoChip) is one switch for every chart in this browser, kept across refreshes.
   The pure data boxes below draw nothing while it is folded; tables inside other painters check infoOpen themselves (targets, KZS, BPR, own order flow). */
const BOX_OPEN = {v: store.get(LS+"_boxopen", true) !== false};
Object.defineProperty(CandleChart.prototype, "infoOpen", {configurable:true, get(){ return BOX_OPEN.v; },
  set(v){ BOX_OPEN.v = v !== false; store.set(LS+"_boxopen", BOX_OPEN.v); XTZ_CHARTS.forEach(ch => { if (ch !== this && ch.cv && ch.cv.isConnected) ch.draw(); }); }});
["ewMTFBox", "ewScenBox", "paintGauge", "paintRead", "paintSyncCard"].forEach(k => { const f = CandleChart.prototype[k]; if (!f) return;
  CandleChart.prototype[k] = function(...a){ if (this.infoOpen === false){ if (k === "ewMTFBox") this._mtfBottom = 0; return; } return f.apply(this, a); }; });
