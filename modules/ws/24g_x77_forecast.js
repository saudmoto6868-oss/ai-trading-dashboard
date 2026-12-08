/* X77-FORECAST-BEGIN (owner 2026-12-06: "the indicator must DRAW, not talk: every pattern from the pictures, drawn the moment it shows,
   with the expected next move"). X77 on = every pattern found on the CLOSED candles is drawn (its lines) with its rule plan: entry, stop,
   target and a dashed path into the future bars. The path is the pattern's textbook measured move - a rule target, NOT a probability; a
   win rate needs the signal ledger (chart / picture patterns that trigger are recorded there under src "x77", forward only).
   Sources: chart patterns (cpFind), harmonics (harmFind), Elliott / Gann calls (schoolCall), picture setups (picFind, 21i), scanner plan. */
const X77_SKIP = {cp_tl_support:1, cp_tl_resist:1, cp_channel_up:1, cp_channel_dn:1, cp_channel_h:1};   // lines only: no breakout rule with a measured target
function x77Plans(d, extra){   // d = closed candles -> [{id, name, dir:"long"|"short", state:"forming"|"triggered", entry, stop, target, bars, lines:[[i0,p0,i1,p1]], alt}]
  const n = d.length, out = []; if (n < 60) return out; const c = d[n-1].c; let atr = 0; for (let i = n - 14; i < n; i++) atr += Math.max(d[i].h - d[i].l, Math.abs(d[i].h - d[i-1].c), Math.abs(d[i].l - d[i-1].c))/14;
  const push = (id, name, dir, entry, stop, target, bars, lines, alt, st) => {   // st: the finder's own state (a limit entry waiting for a retest is not 'triggered' just because price is beyond it)
    if (![entry, stop, target].every(v => isFinite(v) && v > 0)) return; const up = dir === "long";
    if (up ? !(stop < entry && entry < target) : !(stop > entry && entry > target)) return;
    if (Math.abs(entry - stop) > 8*atr || Math.abs(target - entry) > 20*atr || Math.abs(entry - c) > 8*atr) return;   // a plan far off this timeframe's scale is not a forecast for this chart
    if (up ? (c >= target || c <= stop) : (c <= target || c >= stop)) return;   // already done or already failed: nothing left to forecast
    out.push({id, name, dir, state:st || ((up ? c > entry : c < entry) ? "triggered" : "forming"), entry, stop, target, bars:Math.max(8, Math.min(40, Math.round(bars || 12))), lines:lines || [], alt:!!alt}); };
  try { const P = cpFind(d); Object.keys(P).forEach(id => { if (X77_SKIP[id]) return; const S = P[id]; if (!S || !S.length) return; const nm = CP_NAMES[id] || [id, id, null];
      const i0 = Math.max(0, Math.min(...S.map(s => s[0]))), ends = S.map(s => s[3]), U = Math.max(...ends), L = Math.min(...ends); let hi = -Infinity, lo = Infinity;
      for (let i = i0; i < n; i++){ if (d[i].h > hi) hi = d[i].h; if (d[i].l < lo) lo = d[i].l; }
      const two = S.length === 2 && U - L > 1e-9*U, gap = two ? Math.max(Math.abs(S[0][1] - S[1][1]), U - L) : 0, name = Lg(nm[0], nm[1]);
      const one = dir => { if (two){ dir === "long" ? push(id, name, dir, U, L, U + gap, (n - i0)/2, S, !nm[2]) : push(id, name, dir, L, U, L - gap, (n - i0)/2, S, !nm[2]); }   // two lines: break of one line, stop at the other, target = widest part of the pattern
        else if (dir === "long"){ const H = U - lo; push(id, name, dir, U, U - H/2, U + H, (n - i0)/2, S, !nm[2]); }   // one level (neckline): target = pattern height, stop = half of it
        else { const H = hi - L; push(id, name, dir, L, L + H/2, L - H, (n - i0)/2, S, !nm[2]); } };
      if (nm[2]) one(nm[2] === "buy" ? "long" : "short"); else { one("long"); one("short"); } }); } catch(e){}
  try { harmFind(d, 3).slice(0, 2).forEach(h => { const q = h.plan, L = h.pts[h.pts.length-1]; if (!q || !L || L.i < n - 6) return;
      push("harm", h.name, q.dir, q.entry, q.stop, q.tps[0], 14, h.pts.slice(1).map((p, k) => [h.pts[k].i, h.pts[k].p, p.i, p.p])); }); } catch(e){}
  [["elliott", "ew", "Elliott golden zone", "إليوت: المنطقة الذهبية"], ["gann", "gann", "Gann 1x1 cross", "جان: عبور 1x1"]].forEach(([k, id, en, ar]) => {
    try { const q = schoolCall(d, k); if (q) push(id, Lg(en, ar), q.dir, q.entry, q.stop, q.tps[0], 12, []); } catch(e){} });
  [typeof picFind === "function" && picFind, typeof picMaFind === "function" && picMaFind, typeof picSmcFind === "function" && picSmcFind].forEach(f => { try { if (f) f(d).forEach(q => push(q.id, Lg(q.name[0], q.name[1]), q.dir, q.entry, q.stop, q.target, 14, (q.pts || []).slice(1).map((p, k) => [q.pts[k][0], q.pts[k][1], p[0], p[1]]), false, q.state)); } catch(e){} });   // picture setups: 21i (price action), 21j (moving averages / Kell), 21k (entry models)
  (extra || []).forEach(q => push(q.id, q.name, q.dir, q.entry, q.stop, q.target, 12, [], false, q.state || "forming"));
  const M = [];   // matching plans (same side, entry within 0.2 %, target within 0.4 %) are ONE idea seen by several methods: merge, count the agreement
  out.forEach(p => { const m = M.find(q => q.dir === p.dir && Math.abs(q.entry - p.entry) <= .002*p.entry && Math.abs(q.target - p.target) <= .004*p.target);
    if (m){ m.n++; m.also.push(p.name); if (!m.lines.length) m.lines = p.lines; if (p.state === "triggered") m.state = "triggered"; if (!p.alt) m.alt = false; } else M.push(Object.assign(p, {n:1, also:[]})); });
  const side = {long:0, short:0}; M.forEach(p => { if (!p.alt) side[p.dir] += p.n; });   // related: how many methods point the same way
  M.forEach(p => { p.agree = side[p.dir]; p.against = side[p.dir === "long" ? "short" : "long"]; });
  const rank = p => (p.alt ? 1e3 : 0) + (p.state === "triggered" ? 0 : 100) - 10*p.n - p.agree;   // one-sided, broken out, most agreement first
  return M.sort((a, b) => rank(a) - rank(b)); }
function x77Pick(P, prev, tol){   // the NOMINATED scenario (owner 2026-12-07: the box flipped long / short within a minute). Sticky: the last pick stays while it is still a live plan;
  const sc = p => p.alt ? 0 : (p.state === "triggered" ? 2 : 1)*p.n, S = {long:0, short:0}; P.forEach(p => { S[p.dir] += sc(p); });   // it changes only when it is gone (done / failed) or the other side leads by 3. A side is nominated only with a clear lead (2, or nothing against)
  const ord = (a, b) => sc(b) - sc(a) || (a.dir < b.dir ? -1 : a.dir > b.dir ? 1 : 0) || a.entry - b.entry || (a.id < b.id ? -1 : 1), t = tol || 1;
  const best = dir => P.filter(p => !p.alt && p.dir === dir).sort(ord)[0] || null, o = d => d === "long" ? "short" : "long";
  const held = prev && P.find(p => !p.alt && p.dir === prev.dir && Math.abs(p.entry - prev.entry) <= .002*t*prev.entry && Math.abs(p.target - prev.target) <= .004*t*prev.target);
  if (held) return S[o(held.dir)] >= S[held.dir] + 3 ? best(o(held.dir)) : held;
  const lead = S.long > S.short ? "long" : "short", hi = S[lead], lo = S[o(lead)];
  return hi > 0 && (hi >= lo + 2 || !lo) ? best(lead) : null; }
CandleChart.prototype.x77Calc = function(){   // once per new CLOSED candle (never on every paint); the forming bar is left out so a plan does not appear and vanish
  const D = this.data, n = D.length; if (n < 61) return []; const k = (this.sym || "") + "|" + (this.tf || "") + "|" + n + "|" + D[n-2].t;
  if (this._x7 && this._x7.k === k) return this._x7.v;
  const ex = [], X = (typeof CFG !== "undefined" && CFG.x77) || {}, KM = X.keys || {}, SC = X.schools || {}, ar = lang === "ar";
  const sch = keys => [...new Set((keys || []).map(k => KM[k] || "S_OTHER"))].slice(0, 2).map(s => (SC[s] || [s, s])[ar ? 0 : 1]).join(" + ");
  const row = (e, tf) => { const q = e.plan; if (!q || !(q.entry > 0) || !(q.stop > 0)) return; const tp = (q.tps || [])[0] || q.target; if (!(tp > 0)) return;
    ex.push({id:"scan:" + tf, name:tf + " " + (sch(e.keys) || Lg("scanner", "السكانر")), dir:(e.direction || e.dir) === "bullish" ? "long" : "short", entry:+q.entry, stop:+q.stop, target:+tp}); };
  try { readyList(true).filter(e => e.symbol === this.sym).slice(0, 6).forEach(e => row(e, e.tf || e.tfk || "")); } catch(e){}   // the server scanner: every detector, every scanned timeframe
  const ov = this.overlay; if (ov && ov.plan && !ex.length) row(ov, ov.tf || this.tf || "");
  const R = this._x7reg || {}, tNow = D[n-2].t, bar = D[n-1].t - D[n-2].t;   // plans written by the chart's own strategies (Kill Zone Sniper, 2.6, Gann zones, BPR ...) while they are on
  Object.keys(R).forEach(k => { const q = R[k]; if (tNow - q.t > 30*bar){ delete R[k]; return; } ex.push(q); });
  const v = x77Plans(D.slice(0, -1), ex); this._x7 = {k, v}; const pk0 = this._x7p, sk = (this.sym || "") + "|" + (this.tf || "");
  v.pick = x77Pick(v, pk0 && pk0.k === sk ? pk0.p : null); this._x7p = {k:sk, p:v.pick && {dir:v.pick.dir, entry:v.pick.entry, target:v.pick.target}};
  { const q = v.pick, o = pk0 && pk0.k === sk && pk0.p;   // ledger src "x77pick": a NEWLY nominated plan, once (docs/X77_PREREG_2026-12-08_PICK.md)
    if (q && this.ledgerAdd && !(o && o.dir === q.dir && Math.abs(o.entry - q.entry) <= .002*o.entry)){ this._x7own = true; try { this.ledgerAdd({src:"x77pick", sub:q.id, tBar:D[n-2].t, dir:q.dir, entry:q.entry, sl:q.stop, tps:[q.target]}); } catch(e){} finally { this._x7own = false; } } }
  this._x7L = this._x7L || {}; v.forEach(p => {   // ledger: chart / picture patterns that triggered, once per pattern per 20 bars (harmonic / Elliott / Gann / scanner record themselves)
    if (p.state !== "triggered" || !/^(cp_|pic_)/.test(p.id) || !this.ledgerAdd) return; const key = p.id + p.dir, t = D[n-2].t, last = this._x7L[key];
    if (last && t - last < 20*(D[n-1].t - D[n-2].t)) return; this._x7L[key] = t;
    this._x7own = true; try { this.ledgerAdd({src:"x77", sub:p.id, tBar:t, dir:p.dir, entry:p.entry, sl:p.stop, tps:[p.target]}); } finally { this._x7own = false; } });
  return v; };
CandleChart.prototype.paintX77 = function(c, py, PR){
  const P = this.x77Calc(), n = this.data.length; if (!P.length) return;
  c.save(); c.beginPath(); c.rect(0, 0, PR, this.PB || 1e5); c.clip(); c.font = "bold 10px sans-serif"; c.textBaseline = "middle";
  const xl = this.x(n - 2), pk = P.pick; let nL = 0, nS = 0;
  P.forEach(p => { if (!p.alt) p.dir === "long" ? nL += p.n : nS += p.n; });
  (pk ? [pk].concat(P.filter(p => p !== pk).slice(0, 5)) : P.slice(0, 6)).forEach((p, q) => { const up = p.dir === "long", col = up ? "#0ecb81" : "#f6465d", main = p === pk, dim = main ? 1 : pk ? .45 : .7;   // only the nominated scenario gets the box; the rest are thin and faint
    c.setLineDash([]); c.strokeStyle = col; c.lineWidth = main ? 2 : 1.2; c.globalAlpha = (p.alt ? .55 : .9)*dim;
    p.lines.forEach(([i0, p0, i1, p1]) => { c.beginPath(); c.moveTo(this.x(i0), py(p0)); c.lineTo(this.x(i1), py(p1)); c.stroke(); });   // the pattern itself
    let x1 = Math.min(this.x(n - 2 + p.bars), PR - 6), x0 = xl; if (x1 - x0 < 60) x0 = x1 - 60;   // no room right of the last candle: draw over the newest bars instead of hiding
    const w = x1 - x0, yE = py(p.entry), yS = py(p.stop), yT = py(p.target), yC = py(this.data[n-2].c);
    if (main){ c.globalAlpha = .13; c.fillStyle = "#0ecb81"; c.fillRect(x0, Math.min(yE, yT), w, Math.abs(yT - yE)); c.fillStyle = "#f6465d"; c.fillRect(x0, Math.min(yE, yS), w, Math.abs(yS - yE));
      c.globalAlpha = .9; c.lineWidth = 1; c.setLineDash([2, 3]); [[yE, "#e6e8ea"], [yS, "#f6465d"], [yT, "#0ecb81"]].forEach(([y, k]) => { c.strokeStyle = k; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke(); }); }
    const pb = (yS - yE)*.3, pts = p.state === "triggered" ? [[x0, yC], [x0 + w*.3, yC + (yE - yC)*.6], [x1, yT]]   // broke out: a shallow dip back toward the entry, then the target
      : [[x0, yC], [x0 + w*.3, yE], [x0 + w*.5, yE + pb], [x1, yT]];   // still forming: reach the entry, a small pullback, then the target
    c.globalAlpha = (p.alt ? .5 : 1)*dim; c.strokeStyle = col; c.lineWidth = main ? 2.4 : 1.1; c.setLineDash([6, 4]); c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke();
    const [ax, ay] = pts[pts.length-2], an = Math.atan2(yT - ay, x1 - ax); c.setLineDash([]); c.fillStyle = col; c.beginPath(); c.moveTo(x1, yT);
    c.lineTo(x1 - 9*Math.cos(an - .4), yT - 9*Math.sin(an - .4)); c.lineTo(x1 - 9*Math.cos(an + .4), yT - 9*Math.sin(an + .4)); c.closePath(); c.fill();
    const rr = Math.abs(p.target - p.entry)/Math.abs(p.entry - p.stop), txt = (main ? (up ? "▲ " + Lg("LONG", "شراء") : "▼ " + Lg("SHORT", "بيع")) + " · " + [p.name].concat(p.also).slice(0, 3).join(" + ") + (p.n > 3 ? " +" + (p.n - 3) : "") : p.name + (p.n > 1 ? " +" + (p.n - 1) : "")) + (p.state === "triggered" ? " ✓" : "") + " · " + rr.toFixed(1) + "R";   // the nominated one names its methods
    c.textAlign = "right"; const tw = c.measureText(txt).width + 8, ty = yT + (up ? -9 : 9) - (up ? 1 : -1)*12*Math.floor(q/2);
    c.globalAlpha = .8*dim; c.fillStyle = "rgba(11,14,17,.85)"; c.fillRect(x1 - tw, ty - 7, tw, 14); c.globalAlpha = dim; c.fillStyle = col; c.fillText(txt, x1 - 4, ty); }); c.globalAlpha = 1;
  if (nL + nS > 1 || !pk){ const t = "X77 ▲" + nL + " ▼" + nS + (pk ? "" : " · " + Lg("no clear side", "مفيش اتجاه واضح")); c.textAlign = "right"; c.fillStyle = "rgba(11,14,17,.85)"; c.fillRect(PR - c.measureText(t).width - 14, 20, c.measureText(t).width + 10, 16);
    c.fillStyle = !pk ? "#ffc107" : pk.dir === "long" ? "#0ecb81" : "#f6465d"; c.fillText(t, PR - 9, 28); }
  c.restore(); };
{ const P = CandleChart.prototype, f = P.ledgerAdd;   // every strategy that writes a plan to the ledger is also drawn by X77 (so X77 covers them all without knowing each one)
  if (typeof f === "function") P.ledgerAdd = function(o){ try { if (!this._x7own && o && o.src !== "x77" && o.entry > 0 && o.sl > 0 && (o.tps || [])[0] > 0){ this._x7reg = this._x7reg || {};
      const k = o.src + "|" + (o.sub || ""), q = this._x7reg[k];   // the first plan of a bar stays (a strategy that rewrites its entry on every tick must not move the box); X77 reads it at the next closed candle
      if (!q || q.t !== o.tBar) this._x7reg[k] = {id:"st:" + o.src, name:o.src + (o.sub ? " " + o.sub : ""), dir:o.dir, entry:+o.entry, stop:+o.sl, target:+o.tps[0], t:o.tBar}; } } catch(e){}
    return f.apply(this, arguments); }; }
/* X77-FORECAST-END */
