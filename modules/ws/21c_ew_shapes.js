/* EWSHAPE-BEGIN Elliott correction shapes + diagonals as labels (same rules and numbers as modules/elliott_shapes.py; tests/test_ew_shapes_js_parity.py) */
const EWShape = {
  abc(a0, a1, a2, a3){   // zigzag / regular_flat / expanded_flat / running_flat, or null
    const A = a1 - a0; if (A === 0) return null;
    const s = A > 0 ? 1 : -1, lenA = Math.abs(A);
    const bRet = s*(a1 - a2)/lenA, bBeyond = bRet > 1.0, cBeyond = s*(a3 - a1) > 0;
    if (bRet <= 0 || bRet > 1.5) return null;
    if (!bBeyond && bRet >= 0.382 && bRet < 0.9 && cBeyond) return "zigzag";
    if (bRet >= 0.9 && bRet <= 1.05 && Math.abs(a3 - a1)/lenA <= 0.10) return "regular_flat";
    if (bBeyond && cBeyond) return "expanded_flat";
    if (bBeyond && !cBeyond) return "running_flat";
    return null;
  },
  impulse(p0, p1, p2, p3, p4, p5){   // impulse / ending_diagonal, or null
    const s = p1 > p0 ? 1 : -1;
    const w1 = s*(p1 - p0), w3 = s*(p3 - p2), w5 = s*(p5 - p4);
    if (Math.min(w1, w3, w5) <= 0) return null;
    if (s*(p2 - p0) <= 0 || s*(p3 - p1) <= 0 || s*(p5 - p3) <= 0) return null;
    const overlap4 = s*(p4 - p1) <= 0;
    if (!overlap4 && !(w3 < w1 && w3 < w5)) return "impulse";
    if (overlap4 && w5 < w3) return "ending_diagonal";
    return null;
  },
  tri(p0, p1, p2, p3, p4, p5){   // contracting / expanding, or null (leg lengths only)
    const legs = [Math.abs(p1-p0), Math.abs(p2-p1), Math.abs(p3-p2), Math.abs(p4-p3), Math.abs(p5-p4)];
    if (Math.min(...legs) <= 0) return null;
    if ([0,1,2,3].every(k => legs[k+1] <= legs[k]*0.95)) return "contracting";
    if ([0,1,2,3].every(k => legs[k+1] >= legs[k]*1.05)) return "expanding";
    return null;
  },
  wxy(p0, p1, p2, p3, p4, p5, p6, p7){   // double_zigzag / double_three / double_combo, or null
    const s = p1 > p0 ? 1 : -1, wLen = Math.abs(p3 - p0);
    if (wLen === 0) return null;
    const xRet = Math.abs(p4 - p3)/wLen;
    if (s*(p4 - p3) >= 0 || s*(p7 - p4) <= 0) return null;
    if (xRet < 0.382 || xRet > 1.0) return null;
    if (s*(p3 - p0) <= 0) return null;
    const w = this.abc(p0, p1, p2, p3), y = this.abc(p4, p5, p6, p7);
    if (!w || !y) return null;
    const wz = w === "zigzag", yz = y === "zigzag";
    if (wz && yz) return "double_zigzag";
    if (!wz && !yz) return "double_three";
    return "double_combo";
  },
  triple(p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11){   // triple_zigzag / triple_three / triple_combo, or null (same rules as triple_shape)
    const s = p1 > p0 ? 1 : -1, wL = Math.abs(p3 - p0), yL = Math.abs(p7 - p4);
    if (wL === 0 || yL === 0) return null;
    const x1 = Math.abs(p4 - p3)/wL, x2 = Math.abs(p8 - p7)/yL;
    if (x1 < 0.382 || x1 > 1.0 || x2 < 0.382 || x2 > 1.0) return null;
    if (s*(p4 - p3) >= 0 || s*(p8 - p7) >= 0) return null;
    if (s*(p7 - p4) <= 0 || s*(p11 - p8) <= 0) return null;
    const w = this.abc(p0, p1, p2, p3), y = this.abc(p4, p5, p6, p7), z = this.abc(p8, p9, p10, p11);
    if (!w || !y || !z) return null;
    const k = [w === "zigzag", y === "zigzag", z === "zigzag"];
    if (k.every(Boolean)) return "triple_zigzag";
    if (!k.some(Boolean)) return "triple_three";
    return "triple_combo";
  },
  notes(p){   // same as Python impulse_notes: extended wave / truncated 5th on the newest six pivots
    if (p.length < 6) return []; const [p0, p1, p2, p3, p4, p5] = p.slice(-6), s = p1 > p0 ? 1 : -1, w1 = s*(p1 - p0), w3 = s*(p3 - p2), w5 = s*(p5 - p4), out = [];
    if (this.impulse(p0, p1, p2, p3, p4, p5) === "impulse"){ [[1, w1, w3, w5], [3, w3, w1, w5], [5, w5, w1, w3]].forEach(([k, a, b, c]) => { if (a >= 1.618*b && a >= 1.618*c) out.push("extended_" + k); }); }
    else if (Math.min(w1, w3, w5) > 0 && s*(p2 - p0) > 0 && s*(p3 - p1) > 0 && s*(p4 - p1) > 0 && !(w3 < w1 && w3 < w5) && s*(p5 - p3) <= 0) out.push("truncated_5");
    return out;
  },
  tail(p){   // same order as Python classify_tail
    const n = p.length;
    if (n >= 12){ const t = this.triple(...p.slice(n-12)); if (t) return t; }
    if (n >= 8){ const w = this.wxy(...p.slice(n-8)); if (w) return w; }
    if (n >= 6){ const q = p.slice(n-6); let t = this.tri(...q) || this.impulse(...q);
      if (t === "ending_diagonal" && n >= 8){ const sd = q[1] > q[0] ? 1 : -1; if (sd*(q[0] - p[n-8]) < 0) t = "leading_diagonal"; }   // same rule as Python diagonal_kind
      if (t) return t; }
    if (n >= 4){ const a = this.abc(...p.slice(n-4)); if (a) return a; }
    return null;
  }
};
/* EWSHAPE-END */
Object.assign(CandleChart.prototype, {
  ewShapeLabel(){   // newest shape label from the zigzag pivots (null when none)
    const z = this.ewZZ();
    const P = z.map(q => q.p), name = EWShape.tail(P), NT = {extended_1:["wave 1 extended","الموجة 1 ممتدة"], extended_3:["wave 3 extended","الموجة 3 ممتدة"], extended_5:["wave 5 extended","الموجة 5 ممتدة"], truncated_5:["truncated 5th (wave 5 failed to pass wave 3)","موجة 5 فاشلة (ما عدتش نهاية الموجة 3)"]};
    const notes = EWShape.notes(P).map(k => Lg(NT[k][0], NT[k][1])).join(" · ");
    if (!name) return notes ? Lg("Shape: ", "الشكل: ") + notes : null;
    const T = {zigzag:["zigzag (A-B-C)","زيجزاج (A-B-C)"], regular_flat:["regular flat","فلات عادي"], expanded_flat:["expanded flat","فلات ممتد"],
      running_flat:["running flat","فلات جاري"], impulse:["impulse 1-5","دافعة 1-5"], ending_diagonal:["ending diagonal","دياجونال نهائي"], leading_diagonal:["leading diagonal","دياجونال بادئ"],
      contracting:["contracting triangle","مثلث متقارب"], expanding:["expanding triangle","مثلث متسع"],
      double_zigzag:["double zigzag (W-X-Y)","زيجزاج مزدوج (W-X-Y)"], double_three:["double three (W-X-Y)","ثلاثي مزدوج (W-X-Y)"],
      double_combo:["combo (W-X-Y)","مركب (W-X-Y)"], triple_zigzag:["triple zigzag (W-X-Y-X-Z)","زيجزاج ثلاثي (W-X-Y-X-Z)"],
      triple_three:["triple three (W-X-Y-X-Z)","ثلاثي ثلاثي (W-X-Y-X-Z)"], triple_combo:["triple combo (W-X-Y-X-Z)","ثلاثي مركب (W-X-Y-X-Z)"]}[name];
    return T ? Lg("Shape: "+T[0], "الشكل: "+T[1]) + (notes ? " · " + notes : "") : (notes ? Lg("Shape: ", "الشكل: ") + notes : null);
  }
});

Object.assign(CandleChart.prototype, {
  paintEWfib(c, py, w){   // Elliott Fibonacci zone of the newest full impulse: 0.5 / 0.618 / 0.764 / 0.854 from the wave-5 end over the wave-1 range (our measurement)
    if (!w || !w.pts || w.pts.length < 6) return;
    const p0 = w.pts[0].p, p1 = w.pts[1].p, p5 = w.pts[5], rng = p1 - p0; if (!rng) return;
    const x0 = this.x(p5.i), PR = this.PR, col = "#b57cff";
    c.save(); c.setLineDash([3,3]); c.strokeStyle = col; c.fillStyle = col; c.globalAlpha = .75; c.font = "10px sans-serif"; c.textAlign = "left"; c.textBaseline = "middle";
    for (const lvl of [0.5, 0.618, 0.764, 0.854]){
      const pr = p5.p - lvl*rng, y = py(pr); c.beginPath(); c.moveTo(x0, y); c.lineTo(PR, y); c.stroke();
      c.fillText(lvl.toFixed(3), Math.min(PR - 34, x0 + 4), y - 7);
    }
    c.restore();
  },
  paintGannOffset(c, py, i0, i1, PB){   // Gann offset lines (our definition): 15 / 45 / 60 deg from the last swing axis, 1 unit = ATR per bar
    const z = this.ewZZ(); if (z.length < 2) return;
    const a = z[z.length-2], b = z[z.length-1]; const bars = b.i - a.i; if (!bars) return;
    const slope = (b.p - a.p)/bars, dir = slope >= 0 ? 1 : -1;
    const d = this.data.slice(Math.max(0, this.data.length - 14)); const unit = d.reduce((s, r) => s + (r.h - r.l), 0)/Math.max(1, d.length); if (!unit) return;
    const base = Math.atan2(Math.abs(slope), unit), PR = this.PR, col = "#f7b500";
    c.save(); c.setLineDash([5,4]); c.strokeStyle = col; c.globalAlpha = .7; c.lineWidth = 1; c.font = "10px sans-serif"; c.fillStyle = col;
    for (const off of [15, 45, 60]){
      const ang = base + off*Math.PI/180; if (ang >= Math.PI/2) continue;
      const x0 = this.x(b.i), y0 = py(b.p), bwPx = Math.max(1e-9, this.bw), barsToEdge = (PR - x0)/bwPx;
      const pEnd = b.p + dir*Math.tan(ang)*unit*barsToEdge;   // price at the right edge, same slope in scaled units
      c.beginPath(); c.moveTo(x0, y0); c.lineTo(PR, py(pEnd)); c.stroke();
      c.fillText(off+"°", Math.min(PR - 28, x0 + 6), y0 - 6);
    }
    c.restore();
  }
});
/* EWEXPL-BEGIN plain-language Elliott explainer: diagonal trendlines, wave-by-wave caption (labels only) */
const EW_WAVE_TEXT = {
  "0": ["start of the move", "بداية الحركة"],
  "1": ["wave 1: first push, often the smallest", "موجة 1: أول دفعة، غالباً الأصغر"],
  "2": ["wave 2: pullback, never goes past the start of wave 1", "موجة 2: تصحيح، ما تعديش بداية موجة 1"],
  "3": ["wave 3: usually the strongest, never the shortest", "موجة 3: غالباً الأقوى، ومش الأقصر"],
  "4": ["wave 4: pullback, stays out of wave 1's price area", "موجة 4: تصحيح، ما تدخلش منطقة موجة 1"],
  "5": ["wave 5: last push, often shows weakening momentum", "موجة 5: آخر دفعة، غالباً الزخم بيضعف"]
};
Object.assign(CandleChart.prototype, {
  paintEWdiag(c, py){   // leading or ending diagonal on the newest six pivots: draw its two converging lines and say which one
    const z = this.ewZZ(); if (z.length < 6) return;
    const name = EWShape.tail(z.map(q => q.p)); if (name !== "ending_diagonal" && name !== "leading_diagonal") return;
    const Q = z.slice(-6), P = Q.map(q => ({x: this.x(q.i), y: py(q.p)})), up = Q[1].p > Q[0].p;
    const PR = this.PR, col = up ? "#0ecb81" : "#f6465d";
    const line = (a, b) => { const dx = b.x - a.x || 1e-9, m = (b.y - a.y)/dx; c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(PR, a.y + m*(PR - a.x)); c.stroke(); };
    c.save(); c.setLineDash([6,4]); c.strokeStyle = col; c.globalAlpha = .8; c.lineWidth = 1;
    line(P[1], P[3]); line(P[3], P[5]);   // the pivots 1, 3, 5
    line(P[0], P[2]); line(P[2], P[4]);   // the pivots 0, 2, 4
    c.restore();
    this.indNote(c, 5, name === "leading_diagonal"
      ? Lg("Leading diagonal: a wedge that starts a move (wave 1 or A)", "دياجونال بادئ: وتد بيبدأ حركة (موجة 1 أو A)")
      : Lg("Ending diagonal: a wedge that ends a move (wave 5 or C)", "دياجونال نهائي: وتد بينهي حركة (موجة 5 أو C)"));
  },
  ewWaveCaption(c, w, n){   // one line per wave: what it is and what to expect (teaching text, not a forecast)
    if (!w || !w.pts || w.pts.length < 2) return;
    const k = String(w.pts.length - 1);
    const t = EW_WAVE_TEXT[k]; if (!t) return;
    const dg = ewDegree(this.tf), sub = ewDegree(this.tf, 1);
    this.indNote(c, n, "[" + Lg(dg[0], dg[1]) + "] " + Lg("Now: ", "دلوقتي: ") + Lg(t[0], t[1]) + Lg(" · waves inside: ", " · الموجات جوه: ") + Lg(sub[0], sub[1]));
  }
});
/* Elliott degrees by chart timeframe (a common mapping, not a fixed standard): the main count gets the degree of its timeframe, the waves inside it one degree lower. */
const EW_DEGREES = [["Subminuette","سب مينيوت"],["Minuette","مينيوت"],["Minute","مينت"],["Minor","ماينور"],["Intermediate","إنترميديت"],["Primary","برايماري"],["Cycle","سايكل"],["Supercycle","سوبر سايكل"]];
function ewDegree(tf, lower){ const r = String(tf || ""), t = r.toLowerCase();
  const i = r === "1M" || /^(1mo|1mth|1month)$/.test(t) ? 6 : /^1y$/.test(t) ? 7 : t === "1w" ? 5 : /^(1d|3d)$/.test(t) ? 4 : /^(2|4|6|12)h$/.test(t) ? 3 : /^1h$/.test(t) ? 2 : /^(15|30)m$/.test(t) ? 1 : /^(1|3|5)m$/.test(t) ? 0 : 3;
  return EW_DEGREES[Math.max(0, i - (lower ? 1 : 0))]; }
/* EWEXPL-END */
Object.assign(CandleChart.prototype, {
  ewZZ(){   // zig-zag pivots of the main Elliott swing size, cached per data state (length, last close, timeframe)
    const d = this.data, k = d.length + ":" + (d.length ? d[d.length-1].c : 0) + ":" + this.tf;
    if (this._zzC && this._zzC.k === k) return this._zzC.v;
    const v = harmZigzag(d, zzDev(d, 2.5, 0.001, 0.025), 3); this._zzC = {k, v}; return v;
  }
});
/* SIDES-BEGIN buy-side / sell-side liquidity: untaken swing highs (BSL, buy-side, above) and swing lows (SSL, sell-side, below). Labels only. */
Object.assign(CandleChart.prototype, {
  paintSides(c, py, i0, i1, PB){
    if (!this.data || this.data.length < 20) return;
    const z = this.ewZZ(), n = this.data.length;
    const PR = this.PR; let nb = 0, ns = 0;
    for (let j = z.length - 1; j >= 0 && (nb < 3 || ns < 3); j--){
      const q = z[j]; let taken = false;
      for (let m = q.i + 1; m < n && !taken; m++){ const b = this.data[m]; taken = q.k === "H" ? b.h > q.p : b.l < q.p; }
      if (taken) continue;
      const high = q.k === "H"; if (high ? nb >= 3 : ns >= 3) continue; if (high) nb++; else ns++;
      const x0 = this.x(q.i), y = py(q.p), col = high ? "#4aa3ff" : "#f6465d";
      c.save(); c.setLineDash([2,3]); c.strokeStyle = col; c.globalAlpha = .6; c.beginPath(); c.moveTo(x0, y); c.lineTo(PR, y); c.stroke(); c.restore();
      c.save(); c.font = "bold 9px sans-serif"; c.fillStyle = col; c.textAlign = "left"; c.textBaseline = high ? "bottom" : "top";   // label at the swing itself, clear of the corner boxes
      c.fillText(high ? Lg("BSL · buy-side liquidity", "BSL · سيولة شراء") : Lg("SSL · sell-side liquidity", "SSL · سيولة بيع"), Math.min(x0 + 6, PR - 130), y + (high ? -2 : 2)); c.restore();
    }
  },
  ewSubLine(c, n){   // the count inside the newest wave (smaller swing size). One line; labels only.
    const sub = this.ewCount(1.0)[0]; if (!sub || !sub.pts) return;
    const txt = sub.pts.length >= 6 ? Lg("inside the newest wave: sub 1-5 done", "جوه آخر موجة: الفرعية 1-5 خلصت")
      : Lg("inside the newest wave: sub-wave " + (sub.pts.length - 1) + " so far", "جوه آخر موجة: موجة فرعية " + (sub.pts.length - 1) + " لحد دلوقتي");
    this.indNote(c, n, txt);
  }
});
/* SIDES-END */
/* PROJ-BEGIN expected zone for the wave that is forming (a description, not a forecast). Key X hides / shows it. */
// owner 2026-12-06 "boxes I closed open again after a refresh": the four Elliott switches (✕, keys X / F / E / H, Indicators rows) are saved in this browser
const EW_BOX = Object.assign({projOn:true, mtfOn:true, scenOn:true, histOn:true}, store.get(LS+"_ewbox", {}) || {});
["projOn","mtfOn","scenOn","histOn"].forEach(k => Object.defineProperty(CandleChart, k, {configurable:true, get:() => EW_BOX[k] !== false, set:v => { EW_BOX[k] = !!v; store.set(LS+"_ewbox", EW_BOX); }}));
document.addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.target.isContentEditable) return;   // Ctrl+F stays the browser find
  if (e.key === "x" || e.key === "X") CandleChart.projOn = !CandleChart.projOn;
  if (e.key === "f" || e.key === "F") CandleChart.mtfOn = !CandleChart.mtfOn; });
Object.assign(CandleChart.prototype, {
  paintProjection(c, py){
    const f = this._ewf; if (!CandleChart.projOn || !f || !f.pts || f.pts.length < 2) return;
    const P = f.pts, last = P[P.length-1], prev = P[P.length-2], s = f.up ? 1 : -1, w1 = Math.abs(P[1].p - P[0].p) || 1e-12;
    let a, b, lbl;
    if (f.next % 2 === 0){   // waves 2 / 4 are pullbacks: the retracement band of the leg before them
      const leg = Math.abs(last.p - prev.p) || w1; a = last.p - s*0.5*leg; b = last.p - s*0.618*leg; lbl = Lg("expected: wave "+f.next+" pullback 50–61.8 %", "متوقع: موجة "+f.next+" تصحيح 50–61.8 %");
    } else {                 // waves 3 / 5 are pushes: the extension band of wave 1 from the last pivot
      a = last.p + s*1.0*w1; b = last.p + s*1.618*w1; lbl = Lg("expected: wave "+f.next+" push 1.0–1.618 × wave 1", "متوقع: موجة "+f.next+" دفعة 1.0–1.618 × موجة 1");
    }
    const x0 = this.x(last.i), PR = this.PR, y1 = py(Math.max(a, b)), y2 = py(Math.min(a, b));
    c.save(); c.globalAlpha = .12; c.fillStyle = "#b57cff"; c.fillRect(x0, y1, PR - x0, Math.max(2, y2 - y1)); c.globalAlpha = .7; c.strokeStyle = "#b57cff"; c.setLineDash([3,3]); c.strokeRect(x0+.5, y1+.5, PR - x0, Math.max(2, y2 - y1));
    c.globalAlpha = .95; c.fillStyle = "#b57cff"; c.font = "9px sans-serif"; c.textAlign = "right"; c.textBaseline = "top"; c.fillText(lbl + "  · X", PR - 4, y1 + 2);
    // Elliott rules -> the price where this count is wrong (invalidation) and the alternate reading past it; textbook wave targets
    const nx = f.next, inv = nx === 2 ? P[0].p : nx === 3 && P[2] ? P[2].p : nx === 4 && P[1] ? P[1].p : nx === 5 && P[4] ? P[4].p : null;
    const why = {2:Lg("wave 2 can't pass the start of wave 1", "موجة 2 ماتعديش بداية موجة 1"), 3:Lg("wave 3 must not break the wave 2 end", "موجة 3 ماتكسرش نهاية موجة 2"), 4:Lg("wave 4 can't enter wave 1's top", "موجة 4 ماتدخلش منطقة قمة موجة 1"), 5:Lg("wave 5 must not break the wave 4 end", "موجة 5 ماتكسرش نهاية موجة 4")}[nx];
    if (inv != null){ const yi = py(inv); c.globalAlpha = .9; c.strokeStyle = "#f6465d"; c.setLineDash([6,3]); c.lineWidth = 1.2; c.beginPath(); c.moveTo(x0, yi); c.lineTo(PR, yi); c.stroke(); c.setLineDash([]);
      c.fillStyle = "#f6465d"; c.textBaseline = "bottom"; c.fillText(Lg("count invalid past here: ", "العد يبوظ لو عدّى هنا: ") + why, PR - 4, yi - 2);
      c.textBaseline = "top"; c.fillStyle = "#8a94a3"; c.fillText(Lg("alternate: the move was an A-B-C correction, not 1-2-3", "البديل: الحركة كانت تصحيح A-B-C مش 1-2-3"), PR - 4, yi + 2); }
    const T = nx === 3 && P[2] ? [[P[2].p + s*1.618*w1, "w3 = 1.618 × w1"], [P[2].p + s*2.618*w1, "w3 = 2.618 × w1"]] : nx === 5 && P[4] ? [[P[4].p + s*w1, "w5 = w1"], [P[4].p + s*0.618*w1, "w5 = 0.618 × w1"], [P[4].p + s*0.618*Math.abs(P[3].p - P[0].p), "w5 = 0.618 × (w1→w3)"]] : [];
    // Elliott channelling: wave 4 ends near the line through 2 parallel to 1-3; wave 5 ends near the line through 3 parallel to 2-4
    const ch2 = nx === 4 && P[3] ? [P[1], P[3], P[2], Lg("Elliott channel: wave 4 target line (parallel to 1-3 through 2)", "قناة إليوت: خط هدف الموجة 4 (موازي 1-3 من 2)")]
      : nx === 5 && P[4] ? [P[2], P[4], P[3], Lg("Elliott channel: wave 5 target line (parallel to 2-4 through 3)", "قناة إليوت: خط هدف الموجة 5 (موازي 2-4 من 3)")] : null;
    if (ch2){ const [a, b, o, tx] = ch2, m = (b.p - a.p)/((b.i - a.i) || 1), ix = this.x.bind(this), xe = PR, ie = a.i + (xe - ix(a.i))/((ix(a.i + 1) - ix(a.i)) || 1), at = (p0, i0, i) => p0 + m*(i - i0);
      c.strokeStyle = "#b57cff"; c.globalAlpha = .75; c.setLineDash([8,4]); c.lineWidth = 1.2; c.beginPath(); c.moveTo(ix(a.i), py(a.p)); c.lineTo(xe, py(at(a.p, a.i, ie))); c.stroke();
      c.beginPath(); c.moveTo(ix(o.i), py(o.p)); c.lineTo(xe, py(at(o.p, o.i, ie))); c.stroke(); c.setLineDash([]); c.globalAlpha = .95; c.fillStyle = "#b57cff"; c.textBaseline = "bottom";
      c.fillText(tx + "  " + Number(at(o.p, o.i, ie).toPrecision(6)), PR - 4, py(at(o.p, o.i, ie)) - 2); }
    c.textBaseline = "bottom"; T.forEach(([p, t]) => { const y = py(p); c.globalAlpha = .8; c.strokeStyle = "#0ecb81"; c.setLineDash([2,3]); c.beginPath(); c.moveTo(x0, y); c.lineTo(PR, y); c.stroke(); c.setLineDash([]); c.fillStyle = "#0ecb81"; c.fillText(Lg("target ", "هدف ") + t, x0 + 140, y - 1); });
    c.restore();
  }
});
/* PROJ-END */
/* G144-BEGIN Gann square of 144 (same numbers as modules/gann_geom.square_of_144): a 144-bar box from the lowest low of the last 144 bars,
   time lines at the eighths and thirds of 144, price levels at the same fractions of the box's range. Geometry only. */
const SQ144_F = [1/8, 1/4, 1/3, 3/8, 1/2, 5/8, 2/3, 3/4, 7/8, 1];
Object.assign(CandleChart.prototype, {
  paintGann144(c, py, PB){
    const d = this.data, n = d.length; if (n < 30) return;
    const k = n + ":" + d[n-1].c + ":" + this.tf; let g = this._g144 && this._g144.k === k ? this._g144.v : null;
    if (!g){ const w0 = Math.max(0, n - 144); let st = w0; for (let i = w0; i < n; i++) if (d[i].l < d[st].l) st = i;
      const end = Math.min(n, st + 144); let lo = Infinity, hi = -Infinity; for (let i = st; i < end; i++){ lo = Math.min(lo, d[i].l); hi = Math.max(hi, d[i].h); }
      g = {st, lo, hi}; this._g144 = {k, v: g}; }
    const rng = g.hi - g.lo; if (!(rng > 0)) return;
    const x0 = this.x(g.st), x1 = this.x(g.st + 144), PR = this.PR, col = "#d4a017";
    c.save(); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 1; c.font = "9px sans-serif";
    SQ144_F.forEach(f => {   // price levels
      const y = py(g.lo + rng*f); c.globalAlpha = f === .5 || f === 1 ? .55 : .25; c.setLineDash(f === .5 ? [] : [2,4]);
      c.beginPath(); c.moveTo(x0, y); c.lineTo(Math.min(PR, x1), y); c.stroke(); });
    SQ144_F.forEach(f => {   // time lines
      const xb = this.x(g.st + Math.round(144*f)); if (xb < 0 || xb > PR) return; c.globalAlpha = .22; c.setLineDash([2,4]);
      c.beginPath(); c.moveTo(xb, 0); c.lineTo(xb, PB); c.stroke(); c.globalAlpha = .6; c.fillText(String(Math.round(144*f)), xb + 2, PB - 4); });
    c.globalAlpha = .8; c.setLineDash([]); c.textAlign = "left"; c.fillText(Lg("Gann square of 144", "مربع جان 144"), Math.max(4, x0 + 3), py(g.hi) - 4);
    c.restore();
  }
});
/* G144-END */
/* SHLETTERS-BEGIN the letters of the newest shape on its own pivots (A-B-C, W-X-Y-X-Z, triangle A-E with its two lines, diagonal 1-5). Labels only. */
const EW_SHAPE_PTS = {   // shape -> [how many newest pivots it uses, letter per pivot ("" = no label)]
  zigzag: [4, ["", "A", "B", "C"]], regular_flat: [4, ["", "A", "B", "C"]], expanded_flat: [4, ["", "A", "B", "C"]], running_flat: [4, ["", "A", "B", "C"]],
  contracting: [6, ["", "A", "B", "C", "D", "E"]], expanding: [6, ["", "A", "B", "C", "D", "E"]],
  ending_diagonal: [6, ["", "1", "2", "3", "4", "5"]], leading_diagonal: [6, ["", "1", "2", "3", "4", "5"]], impulse: [6, ["", "1", "2", "3", "4", "5"]],
  double_zigzag: [8, ["", "", "", "W", "X", "", "", "Y"]], double_three: [8, ["", "", "", "W", "X", "", "", "Y"]], double_combo: [8, ["", "", "", "W", "X", "", "", "Y"]],
  triple_zigzag: [12, ["", "", "", "W", "X", "", "", "Y", "X", "", "", "Z"]], triple_three: [12, ["", "", "", "W", "X", "", "", "Y", "X", "", "", "Z"]],
  triple_combo: [12, ["", "", "", "W", "X", "", "", "Y", "X", "", "", "Z"]]
};
Object.assign(CandleChart.prototype, {
  paintShapeLetters(c, py){
    const z = this.ewZZ(); if (z.length < 4) return;
    const name = EWShape.tail(z.map(q => q.p)), spec = EW_SHAPE_PTS[name]; if (!spec || z.length < spec[0]) return;
    const Q = z.slice(-spec[0]), col = "#36c5d0", PR = this.PR;
    c.save(); c.strokeStyle = col; c.globalAlpha = .55; c.lineWidth = 1; c.setLineDash([2,3]);
    c.beginPath(); Q.forEach((q, i) => { const x = this.x(q.i), y = py(q.p); i ? c.lineTo(x, y) : c.moveTo(x, y); }); c.stroke();   // the shape's own path
    if (name === "contracting" || name === "expanding"){   // triangle: line A-C(-E) and line B-D, extended to the right edge
      const P = Q.map(q => ({x: this.x(q.i), y: py(q.p)})), line = (a, b) => { const m = (b.y - a.y)/((b.x - a.x) || 1e-9); c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(PR, a.y + m*(PR - a.x)); c.stroke(); };
      c.setLineDash([6,4]); c.globalAlpha = .8; line(P[1], P[3]); line(P[2], P[4]);
    }
    c.setLineDash([]); c.globalAlpha = 1; c.font = "bold 10px sans-serif"; c.textAlign = "center"; c.textBaseline = "middle";
    Q.forEach((q, i) => { const t = spec[1][i]; if (!t) return; const up = q.k === "H", x = this.x(q.i), y = py(q.p) + (up ? -26 : 26);
      c.fillStyle = "#0b0e11"; c.beginPath(); c.arc(x, y, 7, 0, 6.3); c.fill(); c.strokeStyle = col; c.stroke(); c.fillStyle = col; c.fillText(t, x, y + .5); });
    c.restore();
  }
});
/* SHLETTERS-END */
/* EWMTF-BEGIN compact multi-timeframe Elliott status, top-right corner (labels only; reuses ewCount / ewForming / EWShape on each frame's candles) */
const EW_MTF_FRAMES = ["1Y","1M","1W","1D","4H","1H","15m","5m","1m"];   // 1Y is built from the monthly candles (no yearly feed needed)
Object.assign(CandleChart.prototype, {
  ewFrameSummary(rows, tf){   // one frame -> {tf, line}: a short status (done / forming / next) + the shape, labels only
    const o = {data: rows, tf, ewForming: CandleChart.prototype.ewForming};
    const list = CandleChart.prototype.ewCount.call(o), f = o._ewf;
    const z = harmZigzag(rows, zzDev(rows, 2.5, 0.001, 0.025), 3);
    const shape = EWShape.tail(z.map(q => q.p));
    let st = "";
    if (list.length){ const top = list[0];
      if (top.pts.length >= 6 && top.abc.length >= 3) st = Lg("1-5 ✓ ABC ✓", "1-5 ✓ ABC ✓");
      else if (top.pts.length >= 6) st = Lg("1-5 ✓ → ABC", "1-5 ✓ ← ABC");
      else if (top.abc.length) st = Lg("ABC → C", "ABC ← C"); }
    if (f) st = Lg("→ wave " + f.next, "← موجة " + f.next);
    const sh = shape ? EWShape_AR_OR_EN(shape) : "";
    return {tf, line: (st || "—") + (sh ? "  ·  " + sh : "")};
  },
  ewMTFBox(c){   // top-right corner: one line per frame, newest frames first; cached 5 min per frame; drawn only when Elliott is on; × closes it (key F opens it again)
    this._mtfBottom = 0; if (!this.sym) return;
    const store = this._ewMtf || (this._ewMtf = {}), rows = [];
    for (const H of EW_MTF_FRAMES){
      const k = this.sym+"|"+H, e = store[k];
      if (!e || (!e.busy && Date.now() - e.t > 300000)){
        if (H !== "1Y") store[k] = {t: Date.now(), v: e ? e.v : null, busy: true};
        if (H === "1Y") { store[k] = {t: Date.now(), v: store[k] ? store[k].v : null, busy: false}; }   // filled from the 1M fetch below
        else candlesTf(this.sym, H, true, 200).then(r => { store[k] = {t: Date.now(), v: r && r.length > 30 ? this.ewFrameSummary(r, H) : null, busy: false};
          if (H === "1M" && r && r.length > 24) { const yr = {}; r.forEach(x => { const ms = x.t < 1e12 ? x.t*1000 : x.t, y = new Date(ms).getUTCFullYear(); const g = yr[y] || (yr[y] = {t: ms, o: x.o, h: -Infinity, l: Infinity, c: x.c, v: 0}); g.h = Math.max(g.h, x.h); g.l = Math.min(g.l, x.l); g.c = x.c; g.v += (x.v || 0); });
            const ys = Object.keys(yr).sort().map(y => yr[y]); const k1 = this.sym+"|1Y"; store[k1] = {t: Date.now(), v: ys.length > 3 ? this.ewFrameSummary(ys, "1Y") : null, busy: false}; }
          this.draw(); })
          .catch(() => { store[k] = {t: Date.now(), v: null, busy: false}; });
      }
      if (store[k] && store[k].v) rows.push(store[k].v);
    }
    if (!rows.length) return;
    if (CandleChart.mtfOn === false) return;   // key F hides / shows the frame box
    const PR = this.PR, small = PR < 520, show = small ? rows.filter(r => ["1W","1D","4H","1H"].includes(r.tf)) : rows;
    if (!show.length) return;
    c.save(); c.font = (small ? "8px" : "9px") + " ui-monospace,Menlo,Consolas,monospace";
    const lines = show.map(r => r.tf.padEnd(3) + " " + r.line), title = Lg("Elliott · frames (F)", "إليوت · الفريمات (F)");
    const lh = small ? 10 : 11, W = Math.min(Math.max(...lines.map(t => c.measureText(t).width), c.measureText(title).width, 90) + 12, Math.max(120, PR*0.5)), H = 14 + show.length*lh;
    const x0 = PR - W - 4, y0 = 4;
    c.globalAlpha = .82; c.fillStyle = "#0b0e11"; c.fillRect(x0, y0, W, H); c.globalAlpha = 1;
    c.textAlign = "left"; c.textBaseline = "top"; c.fillStyle = "#f0b90b"; c.fillText(title, x0 + 5, y0 + 2);
    c.fillStyle = "#c9d1d9"; lines.forEach((t, i) => c.fillText(t, x0 + 5, y0 + 13 + i*lh, W - 8));
    c.font = "bold 12px sans-serif"; c.fillStyle = "#c5ccd6"; c.textAlign = "center"; c.fillText("×", x0 + W - 8, y0); this._mtfBottom = y0 + H;
    (this._boxX = this._boxX || []).push({x: x0 + W - 16, y: y0, w: 16, h: 13, fn: () => { CandleChart.mtfOn = false; }});
    c.restore();
  },
  paintAutoFib(c, py, dec){   // auto Fibonacci on the newest zigzag leg + confluence zones where the levels of the last 3 legs agree (within 0.25 ATR); levels, not a tested edge
    const d = this.data, n = d.length; if (n < 40) return; const k = n + ":" + d[n-1].c + ":" + d[n-1].h + ":" + d[n-1].l;
    if (!this._af || this._af.k !== k){ const a = cpAtr(d); this._af = {k, zz:cpZigzag(d, a), atr:a[n-1] || 0}; }
    const {zz, atr} = this._af, PR = this.PR, PB = this.PB; if (zz.length < 2){ this.indNote(c, 10, Lg("Auto Fib: no finished swing yet", "فيبو تلقائي: مفيش موجة مكتملة لسه")); return; }
    c.save(); c.beginPath(); c.rect(0, 0, PR, PB); c.clip(); c.font = "10px sans-serif"; c.textAlign = "left";
    const [i0, p0] = zz[zz.length-2], [, p1] = zz[zz.length-1], x0 = Math.max(0, this.x(i0)), cols = {0:"#848e9c", .236:"#f6465d", .382:"#ff9800", .5:"#0ecb81", .618:"#26c6da", .786:"#4aa3ff", 1:"#848e9c"};
    [0, .236, .382, .5, .618, .786, 1].forEach(r => { const pr = p1 - (p1 - p0)*r, y = py(pr); if (y < -2 || y > PB + 2) return; c.strokeStyle = cols[r]; c.globalAlpha = r === .5 || r === .618 ? .9 : .6; c.lineWidth = 1;
      c.setLineDash(r === 0 || r === 1 ? [] : [5,3]); c.beginPath(); c.moveTo(x0, y); c.lineTo(PR, y); c.stroke(); c.globalAlpha = 1; c.fillStyle = cols[r]; c.fillText(Lg("Auto Fib ", "فيبو تلقائي ") + r + "  " + pr.toFixed(dec), x0 + 4, y - 3); });
    c.setLineDash([]);
    const L = []; for (let j = Math.max(0, zz.length - 4); j < zz.length - 1; j++){ const a = zz[j][1], b = zz[j+1][1]; [.382, .5, .618, .786].forEach(r => L.push({p:b - (b - a)*r, leg:j})); }
    const tol = .25*atr, seen = []; L.forEach(q => { const near = L.filter(o => Math.abs(o.p - q.p) <= tol), legs = new Set(near.map(o => o.leg)); if (legs.size < 2 || seen.some(s => Math.abs(s - q.p) <= tol)) return;
      const ctr = near.reduce((t, o) => t + o.p, 0)/near.length; seen.push(ctr); const y1 = py(ctr + tol), y2 = py(ctr - tol); if (y2 < 0 || y1 > PB) return;
      c.fillStyle = "rgba(240,185,11,.16)"; c.fillRect(x0, y1, PR - x0, Math.max(2, y2 - y1)); c.fillStyle = "#f0b90b"; c.textAlign = "right"; c.fillText(Lg("Fib confluence: ", "تلاقي فيبو: ") + legs.size + Lg(" swings  ", " موجات  ") + ctr.toFixed(dec), PR - 4, y1 - 2); c.textAlign = "left"; });
    c.restore();
  },
  paintFibTool(c, d, hs, dec, lab){   // Fib extension / channel / time zones / fan, Gann fan, Gann square of 12, regression channel (drawing tools, 2026-12-04)
    const P = d.pts, col = d.color || "#f0b90b", F = v => Number(v).toFixed(dec), PR = this.PR, line = (x1, y1, x2, y2) => { c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.stroke(); };
    c.save(); c.lineWidth = d.w || 1; c.strokeStyle = col;
    if ((d.type === "fibext" || d.type === "fibchan") && hs.length < 3){ line(hs[0].x, hs[0].y, hs[1].x, hs[1].y); c.restore(); return; }
    if (d.type === "fibext"){ const [A, B, C] = P, leg = B.p - A.p, xs = hs[2].x; c.setLineDash([3,3]); line(hs[0].x, hs[0].y, hs[1].x, hs[1].y); line(hs[1].x, hs[1].y, hs[2].x, hs[2].y); c.setLineDash([]);
      (d.lv || [0, .382, .618, 1, 1.272, 1.618, 2, 2.618]).forEach(r => { const pr = C.p + leg*r, y = this.yp(pr); line(xs, y, PR, y); lab(r + "  " + F(pr), xs + 3, y - 8, col); }); }
    else if (d.type === "fibchan"){ const m = (hs[1].y - hs[0].y)/((hs[1].x - hs[0].x) || 1), off = hs[2].y - (hs[0].y + m*(hs[2].x - hs[0].x));
      (d.lv || [0, .618, 1, 1.618, 2.618]).forEach(r => { const dy = off*r; c.globalAlpha = r === 0 || r === 1 ? 1 : .7; line(hs[0].x, hs[0].y + dy, PR, hs[0].y + m*(PR - hs[0].x) + dy); lab(String(r), PR - 34, hs[0].y + m*(PR - 34 - hs[0].x) + dy - 4, col); }); c.globalAlpha = 1; }
    else if (d.type === "fibtime"){ const ms = Math.abs(P[1].t - P[0].t) || this.secMs(), sg = P[1].t >= P[0].t ? 1 : -1;
      (d.lv || [0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]).forEach(k => { const x = this.tx(P[0].t + sg*k*ms); if (x < 0 || x > PR) return; c.globalAlpha = .7; line(x, 0, x, this.PB); c.globalAlpha = 1; lab(String(k), x + 2, 12, col); }); }
    else if (d.type === "fibfan"){ const [A, B] = P, xA = hs[0].x, yA = hs[0].y, xB = hs[1].x;
      (d.lv || [0, .382, .5, .618]).forEach(r => { const y = this.yp(B.p - (B.p - A.p)*r), m = (y - yA)/((xB - xA) || 1), xe = xB >= xA ? PR : 0; line(xA, yA, xe, yA + m*(xe - xA)); lab(String(r), xB + 3, y - 4, col); }); }
    else if (d.type === "gannfan"){ const xA = hs[0].x, yA = hs[0].y, m1 = (hs[1].y - yA)/((hs[1].x - xA) || 1), xe = hs[1].x >= xA ? PR : 0;
      [[8,"8x1"],[4,"4x1"],[3,"3x1"],[2,"2x1"],[1,"1x1"],[1/2,"1x2"],[1/3,"1x3"],[1/4,"1x4"],[1/8,"1x8"]].forEach(([k, tx]) => { const ye = yA + m1*k*(xe - xA); c.globalAlpha = k === 1 ? 1 : .65; c.lineWidth = k === 1 ? 1.6 : 1; line(xA, yA, xe, ye);
        const xl = xA + (hs[1].x - xA)*Math.min(1.6, 1/Math.max(k, .5)); lab(tx, xl + 2, yA + m1*k*(xl - xA) - 4, col); }); }
    else if (d.type === "gann12"){ const x0 = Math.min(hs[0].x, hs[1].x), x1 = Math.max(hs[0].x, hs[1].x), lo = Math.min(P[0].p, P[1].p), hi = Math.max(P[0].p, P[1].p), main = {3:1, 4:1, 6:1, 8:1, 9:1};
      for (let k = 0; k <= 12; k++){ const pr = lo + (hi - lo)*k/12, y = this.yp(pr), x = x0 + (x1 - x0)*k/12; c.globalAlpha = main[k] || k === 0 || k === 12 ? .9 : .35; c.lineWidth = main[k] ? 1.4 : 1;
        line(x0, y, x1, y); line(x, this.yp(lo), x, this.yp(hi)); if (main[k] || k === 0 || k === 12) lab(k + "/12  " + F(pr), x1 + 3, y - 4, col); }
      c.globalAlpha = .6; line(x0, this.yp(lo), x1, this.yp(hi)); line(x0, this.yp(hi), x1, this.yp(lo)); c.globalAlpha = 1; lab(Lg("Gann square of 12 (reference)", "مربع جان 12 (مرجع)"), x0 + 3, Math.min(this.yp(lo), this.yp(hi)) - 6, col); }
    else if (d.type === "fibarc"){ const R = Math.hypot(hs[1].x - hs[0].x, hs[1].y - hs[0].y), up = hs[0].y > hs[1].y;   // arcs around B with radius r x |AB|, on the side away from A
      line(hs[0].x, hs[0].y, hs[1].x, hs[1].y); (d.lv || [.382, .5, .618, 1]).forEach(r => { c.beginPath(); c.arc(hs[1].x, hs[1].y, R*r, up ? 0 : Math.PI, up ? Math.PI : 2*Math.PI); c.stroke();
        const yl = hs[1].y + (up ? 1 : -1)*R*r; lab(r + "  " + F(P[1].p + (yl - hs[1].y)*(P[0].p - P[1].p)/((hs[0].y - hs[1].y) || 1)), hs[1].x + 3, yl + (up ? 10 : -4), col); }); }
    else if (d.type === "fibspiral"){ const r0 = Math.hypot(hs[1].x - hs[0].x, hs[1].y - hs[0].y), th0 = Math.atan2(hs[1].y - hs[0].y, hs[1].x - hs[0].x), phi = (1 + Math.sqrt(5))/2;   // golden spiral through A-B, centre A
      c.beginPath(); let first = true; for (let th = -4*Math.PI; th <= 2.5*Math.PI; th += .04){ const r = r0*Math.pow(phi, th/(Math.PI/2)); if (r > 6000) break; const x = hs[0].x + r*Math.cos(th0 + th), y = hs[0].y + r*Math.sin(th0 + th);
        if (first){ c.moveTo(x, y); first = false; } else c.lineTo(x, y); } c.stroke(); c.setLineDash([3,3]); line(hs[0].x, hs[0].y, hs[1].x, hs[1].y); c.setLineDash([]); }
    else if (d.type === "fibspeed"){ const xA = hs[0].x, yA = hs[0].y, xB = hs[1].x, yB = hs[1].y, xe = xB >= xA ? PR : 0, rs = d.lv || [.382, .5, .618];   // speed resistance: price fan + time fan from A, grid of the A-B box
      c.globalAlpha = .35; c.setLineDash([2,3]); rs.concat([0, 1]).forEach(r => { const y = yB + (yA - yB)*r, x = xB + (xA - xB)*r; line(xA, y, xB, y); line(x, yA, x, yB); }); c.setLineDash([]); c.globalAlpha = 1;
      line(xA, yA, xe, yA + (yB - yA)/((xB - xA) || 1)*(xe - xA));
      rs.forEach(r => { const y = yB + (yA - yB)*r, m = (y - yA)/((xB - xA) || 1); line(xA, yA, xe, yA + m*(xe - xA)); lab(String(r), xB + 3, y - 4, col);
        const x = xB + (xA - xB)*r, m2 = (yB - yA)/((x - xA) || 1), ye = yA + m2*(xe - xA); c.globalAlpha = .7; line(xA, yA, xe, ye); c.globalAlpha = 1; lab("t" + r, x + 2, yB + (yB > yA ? 12 : -4), col); }); }
    else if (d.type === "gannbox"){ const x0 = Math.min(hs[0].x, hs[1].x), x1 = Math.max(hs[0].x, hs[1].x), lo = Math.min(P[0].p, P[1].p), hi = Math.max(P[0].p, P[1].p), R = [0, .25, .382, .5, .618, .75, 1];   // Gann box: price x time grid
      R.forEach(r => { const pr = lo + (hi - lo)*r, y = this.yp(pr), x = x0 + (x1 - x0)*r, key = r === 0 || r === .5 || r === 1; c.globalAlpha = key ? .9 : .45; c.lineWidth = key ? 1.4 : 1;
        line(x0, y, x1, y); line(x, this.yp(lo), x, this.yp(hi)); lab(r + "  " + F(pr), x1 + 3, y - 4, col); lab(String(r), x + 2, this.yp(lo) + 12, col); });
      c.globalAlpha = .55; line(x0, this.yp(lo), x1, this.yp(hi)); line(x0, this.yp(hi), x1, this.yp(lo)); c.globalAlpha = 1; }
    else if (d.type === "regch"){ const D = this.data, t0 = Math.min(P[0].t, P[1].t), t1 = Math.max(P[0].t, P[1].t), I = []; D.forEach((b, i) => { if (b.t >= t0 && b.t <= t1) I.push(i); });
      if (I.length < 3){ line(hs[0].x, hs[0].y, hs[1].x, hs[1].y); c.restore(); return; }
      const m = I.length; let sx = 0, sy = 0, sxx = 0, sxy = 0; I.forEach(i => { const y = D[i].c; sx += i; sy += y; sxx += i*i; sxy += i*y; });
      const k = (m*sxy - sx*sy)/((m*sxx - sx*sx) || 1), b0 = (sy - k*sx)/m; let ss = 0; I.forEach(i => { const e = D[i].c - (k*i + b0); ss += e*e; }); const sd = Math.sqrt(ss/m), i0 = I[0], i1 = I[m-1];
      [[0, "mid"], [2, "+2σ"], [-2, "-2σ"]].forEach(([z, tx]) => { const p0 = k*i0 + b0 + z*sd, p1 = k*i1 + b0 + z*sd; c.setLineDash(z ? [4,3] : []); line(this.x(i0), this.yp(p0), this.x(i1), this.yp(p1)); lab(tx + " " + F(p1), this.x(i1) + 3, this.yp(p1) - 4, col); }); c.setLineDash([]); }
    c.restore();
  },
  scanMemo(slot, fn){   // a heavy scan on this.data (chart / candle patterns, regime): recomputed when a new candle opens or the data is replaced, else at most every 3 s
    // while the forming candle changes (speed, owner 2026-12-11: every live trade used to re-run every scan on every repaint)
    const d = this.data, n = d.length, k = n + "|" + (n ? d[0].t + "|" + d[n-1].t : ""), m = this[slot], now = Date.now();
    if (m && m.d === d && m.k === k && (m.c === (n ? d[n-1].c : 0) || now - m.at < 3000)) return m.v;
    const v = fn(); this[slot] = {d, k, c:n ? d[n-1].c : 0, at:now, v}; return v; },
  paintCandlePat(c, py){   // candlestick patterns (cdlScan = candles.py) on the visible bars: short code above / below the candle; textbook bias, not tested
    const d = this.data, n = d.length; if (n < 12) return; const list = this.scanMemo("_cdl", () => cdlScan(d, 300)); if (!list.length) return;
    c.save(); c.beginPath(); c.rect(0, 0, this.PR, this.PB); c.clip(); c.font = "bold 9px ui-monospace,Menlo,Consolas,monospace"; c.textAlign = "center";
    list.forEach(([i, ids]) => { const x = this.x(i); if (x < 0 || x > this.PR) return; let up = 0, dn = 0;
      ids.forEach(id => { const m = CDL[id]; if (!m || (!m[2] && !this.cdlNeutral)) return; const sell = m[2] === "sell", col = m[2] === "buy" ? "#0ecb81" : sell ? "#f6465d" : "#9aa4ae";
        c.fillStyle = col; if (sell){ c.fillText(m[3], x, py(d[i].h) - 6 - 10*up); up++; } else { c.fillText(m[3], x, py(d[i].l) + 12 + 10*dn); dn++; } }); });
    c.restore();
    const last = list[list.length - 1]; if (last && last[0] >= n - 3){ const names = last[1].filter(id => CDL[id] && (CDL[id][2] || this.cdlNeutral)).map(id => Lg(CDL[id][0], CDL[id][1]) + (CDL[id][2] ? (CDL[id][2] === "buy" ? " ▲" : " ▼") : ""));
      if (names.length) this.indNote(c, 10, Lg("Candles: ", "الشموع: ") + names.join(" · ") + " · " + Lg("textbook, not tested", "من الكتب، مش متختبر")); }
  },
  paintChartPat(c, py){   // chart patterns (cpFind = patterns.py): lines + name + textbook bias; not a tested edge
    const d = this.data, n = d.length; if (n < 60) return; const P = this.scanMemo("_cp", () => cpFind(d));
    const ids = Object.keys(P); if (!ids.length){ this.indNote(c, 9, Lg("Chart patterns: none on this timeframe now", "شارت باترنز: مفيش نموذج على الفريم ده دلوقتي")); return; }
    c.save(); c.beginPath(); c.rect(0, 0, this.PR, this.PB); c.clip(); c.lineWidth = 1.6; c.font = "bold 10px sans-serif"; c.textAlign = "right";
    ids.forEach((id, q) => { const nm = CP_NAMES[id] || [id, id, null], col = nm[2] === "buy" ? "#0ecb81" : nm[2] === "sell" ? "#f6465d" : "#ffc107";
      c.strokeStyle = col; c.globalAlpha = .85; P[id].forEach(([i0, p0, i1, p1]) => { c.beginPath(); c.moveTo(this.x(i0), py(p0)); c.lineTo(this.x(i1), py(p1)); c.stroke(); });
      const L = P[id][P[id].length - 1]; c.fillStyle = col; c.globalAlpha = 1;
      c.fillText(Lg(nm[0], nm[1]) + (nm[2] ? " · " + (nm[2] === "buy" ? Lg("buy bias", "ميل شراء") : Lg("sell bias", "ميل بيع")) : "") + " · " + Lg("textbook, not tested", "من الكتب، مش متختبر"),
        Math.min(this.PR - 4, this.x(L[2])), py(L[3]) - 6 - 12*q); });
    c.restore();
  },
  paintSchoolTrade(c, py, dec, school){   // Elliott / Gann daily-call rule on this chart's bars (same rules as modules/school_calls.py); a rule to test, not evidence
    const d = this.data, n = d.length; if (n < 60) return; const k = n + ":" + d[n-1].c; this._sc = this._sc || {};
    if (!this._sc[school] || this._sc[school].k !== k) this._sc[school] = {k, v:PlanLock.hold(this.sym+"|"+this.tf+"|"+school, schoolCall(d, school), d[n-1].t, d, this.tf)};   // d = closed candles (21ea), frozen per plan
    const pl = this._sc[school].v; if (!pl) return;
    const long_ = pl.dir === "long", tag = school === "elliott" ? Lg("Elliott", "إليوت") : Lg("Gann", "جان"), F = v => Number(v).toFixed(dec);
    const x0 = Math.max(0, this.x(n-1) - (school === "elliott" ? 40 : 220)), w = Math.max(60, Math.min(170, this.PR - x0 - 4));
    c.save(); c.beginPath(); c.rect(0, 0, this.PR, this.PB); c.clip(); c.font = "bold 9px ui-monospace,Menlo,Consolas,monospace"; c.textAlign = "left";
    const yE = py(pl.entry), yS = py(pl.stop), yT = py(pl.tps[0]);
    c.globalAlpha = .1; c.fillStyle = "#0ecb81"; c.fillRect(x0, Math.min(yE, yT), w, Math.abs(yT - yE)); c.fillStyle = "#f6465d"; c.fillRect(x0, Math.min(yE, yS), w, Math.abs(yS - yE)); c.globalAlpha = .9;
    [[pl.entry, "#4aa3ff", "ENTRY "], [pl.stop, "#f6465d", "SL "], [pl.tps[0], "#0ecb81", "TP 1.5R "]].forEach(([v, cl, tx]) => { const y = py(v); c.strokeStyle = cl; c.setLineDash([3,3]); c.beginPath(); c.moveTo(x0, y); c.lineTo(x0 + w, y); c.stroke(); c.setLineDash([]); c.fillStyle = cl; c.fillText(tx + F(v), x0 + 2, y + (v === pl.entry ? 11 : -3)); });
    c.fillStyle = long_ ? "#0ecb81" : "#f6465d"; c.fillText((long_ ? "▲ " : "▼ ") + tag + " · " + (long_ ? Lg("possible BUY", "شراء محتمل") : Lg("possible SELL", "بيع محتمل")) + " · " + Lg("rule, not evidence", "قاعدة، مش دليل"), x0 + 2, Math.min(yE, yS, yT) - 6);
    c.fillStyle = "#cfd6dd"; c.font = "9px ui-monospace,Menlo,Consolas,monospace"; c.fillText(pl.why, x0 + 2, Math.max(yE, yS, yT) + 12);
    c.restore();
  },
});
function EWShape_AR_OR_EN(name){ const AR = {zigzag:"زيجزاج ABC", regular_flat:"فلات عادي", expanded_flat:"فلات ممتد", running_flat:"فلات جاري", impulse:"دافعة 1-5", ending_diagonal:"دياجونال نهائي", leading_diagonal:"دياجونال بادئ", contracting:"مثلث متقارب", expanding:"مثلث متسع", double_zigzag:"زيجزاج مزدوج", double_three:"ثلاثي مزدوج", double_combo:"مركب W-X-Y", triple_zigzag:"زيجزاج ثلاثي", triple_three:"ثلاثي ثلاثي", triple_combo:"ثلاثي مركب"}; return Lg(name.replace(/_/g," "), AR[name] || name); }
/* EWMTF-END */

/* EWSCEN-BEGIN Elliott scenarios table (key E, × closes it) + every shape found in the history on the chart (key H). Rules turned into
   "if this, then that" lines with their numbers; descriptions, not forecasts, not a tested edge. */
document.addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || e.target.isContentEditable) return;
  if (e.key === "e" || e.key === "E") CandleChart.scenOn = !CandleChart.scenOn;
  if (e.key === "h" || e.key === "H") CandleChart.histOn = !CandleChart.histOn; });
const EW_FAMILY = n => /triple|double/.test(n) ? "combo" : /contracting|expanding/.test(n) ? "tri" : /impulse|diagonal/.test(n) ? "motive" : "abc";
const EW_FAM_COL = {motive:"#0ecb81", abc:"#36c5d0", tri:"#ff9800", combo:"#b57cff"};
Object.assign(CandleChart.prototype, {
  ewHistShapes(){   // newest first, non-overlapping: every shape EWShape.tail finds on a prefix of the pivots (impulse, diagonals, zigzag, flats, triangles, W-X-Y, W-X-Y-X-Z)
    const z = this.ewZZ(), k0 = z.length + ":" + (z.length ? z[z.length-1].i + ":" + z[z.length-1].p : "");
    if (this._ewH && this._ewH.k === k0) return this._ewH.v;
    const P = z.map(q => q.p), out = []; let k = z.length;
    while (k >= 4 && out.length < 40){ const name = EWShape.tail(P.slice(0, k)), sp = name && EW_SHAPE_PTS[name];
      if (sp && k >= sp[0]){ out.push({name, Q: z.slice(k - sp[0], k)}); k = k - sp[0] + 1; } else k--; }
    this._ewH = {k: k0, v: out}; return out;
  },
  paintEWhist(c, py){   // the older shapes (the newest one is drawn by paintShapeLetters): dashed path, small letters, the shape's name at its end
    if (!CandleChart.histOn) return; const H = this.ewHistShapes(), z = this.ewZZ(); if (!H.length) return; const PR = this.PR, PB = this.PB;
    c.save(); c.beginPath(); c.rect(0, 0, PR, PB); c.clip();
    H.forEach((s, j) => { if (j === 0 && s.Q[s.Q.length-1] === z[z.length-1]) return; const col = EW_FAM_COL[EW_FAMILY(s.name)], sp = EW_SHAPE_PTS[s.name];
      const xs = s.Q.map(q => this.x(q.i)); if (Math.max(...xs) < 0 || Math.min(...xs) > PR) return;
      c.strokeStyle = col; c.globalAlpha = .45; c.lineWidth = 1; c.setLineDash([3,3]); c.beginPath(); s.Q.forEach((q, i) => { const y = py(q.p); i ? c.lineTo(xs[i], y) : c.moveTo(xs[i], y); }); c.stroke(); c.setLineDash([]);
      c.globalAlpha = .9; c.fillStyle = col; c.font = "bold 9px sans-serif"; c.textAlign = "center";
      s.Q.forEach((q, i) => { const t = sp[1][i]; if (t) c.fillText(t, xs[i], py(q.p) + (q.k === "H" ? -8 : 15)); });
      const L = s.Q[s.Q.length-1]; c.font = "9px sans-serif"; c.fillText(EWShape_AR_OR_EN(s.name), xs[xs.length-1], py(L.p) + (L.k === "H" ? -19 : 26)); });
    c.restore();
  },
  ewScenarios(){   // -> {now, rows:[[tag, text]], hist} from the newest pivots; same Elliott rules as the expected zone / invalidation line
    const z = this.ewZZ(); if (z.length < 3) return null;
    const F = v => Number(Number(v).toPrecision(6)).toString(), f = this._ewf, name = EWShape.tail(z.map(q => q.p)), rows = [];
    const lbl = this.ewShapeLabel(), last = z[z.length-1];
    let now = f ? Lg("impulse forming: wave " + f.next + " next", "دافعة بتتكون: الموجة " + f.next + " جاية") : (lbl || Lg("no finished shape on the newest pivots", "مفيش شكل مكتمل على آخر القمم والقيعان"));
    if (f && f.pts && f.pts.length >= 2){ const P = f.pts, s = f.up ? 1 : -1, w1 = Math.abs(P[1].p - P[0].p), L = P[P.length-1], Pv = P[P.length-2], nx = f.next;
      const z1 = nx % 2 === 0 ? [L.p - s*.5*Math.abs(L.p - Pv.p), L.p - s*.618*Math.abs(L.p - Pv.p)] : [L.p + s*w1, L.p + s*1.618*w1];
      const inv = nx === 2 ? P[0].p : nx === 3 && P[2] ? P[2].p : nx === 4 && P[1] ? P[1].p : nx === 5 && P[4] ? P[4].p : null;
      rows.push(["1", Lg("Primary: impulse goes on, wave " + nx + " to " + F(z1[0]) + " – " + F(z1[1]) + (inv != null ? "; count wrong past " + F(inv) : ""),
        "الأساسي: الدافعة مكملة، الموجة " + nx + " لـ " + F(z1[0]) + " – " + F(z1[1]) + (inv != null ? "؛ العد يبوظ لو عدّى " + F(inv) : ""))]);
      const cA = P.length >= 3 ? P[2].p + (P[1].p - P[0].p) : null;
      rows.push(["2", cA != null ? Lg("Alternate: it is A-B-C, not 1-2-3: C = A at " + F(cA) + ", then back toward " + F(P[0].p), "البديل: دي A-B-C مش 1-2-3: C = A عند " + F(cA) + " وبعدها رجوع ناحية " + F(P[0].p))
        : Lg("Alternate: this leg is wave A (or C) of a correction, not wave 1", "البديل: الموجة دي A (أو C) في تصحيح، مش موجة 1")]);
      rows.push(["3", Lg("Complex: if it overlaps and goes sideways, a W-X-Y combination (Y ≈ W)", "المركب: لو اتداخلت ومشيت عرضي يبقى W-X-Y مركب (Y ≈ W)")]);
      const cl = this.data[this.data.length-1].c;
      if (inv != null && s*(cl - inv) < 0){   // price already past the invalidation: the impulse count is dead, the alternate leads
        now = Lg("impulse count broken: price " + F(cl) + " is past " + F(inv), "عد الدافعة باظ: السعر " + F(cl) + " عدّى " + F(inv));
        rows.splice(0, 2, ["1", rows[1][1].replace(/^(Alternate|البديل)/, m => m === "البديل" ? "الأساسي الجديد" : "Primary now")], ["2", Lg("Old count back only if price returns past " + F(inv), "العد القديم يرجع بس لو السعر رجع فوق/تحت " + F(inv))]); }
    } else if (name === "impulse" || name === "ending_diagonal" || name === "leading_diagonal"){ const Q = z.slice(-6), s = Q[1].p > Q[0].p ? 1 : -1, all = Q[5].p - Q[0].p, w1 = Math.abs(Q[1].p - Q[0].p);
      rows.push(["1", Lg("Primary: 1-5 done → A-B-C back to 38.2–61.8 % of it: " + F(Q[5].p - all*.382) + " – " + F(Q[5].p - all*.618) + (name === "ending_diagonal" ? " (ending diagonal: fast, to its start " + F(Q[0].p) + ")" : ""),
        "الأساسي: 1-5 خلصت ← تصحيح A-B-C لـ 38.2–61.8 %: " + F(Q[5].p - all*.382) + " – " + F(Q[5].p - all*.618) + (name === "ending_diagonal" ? " (دياجونال نهائي: رجوع سريع لبدايته " + F(Q[0].p) + ")" : ""))]);
      rows.push(["2", Lg("Alternate: wave 5 extends: 1.618 × wave 1 from wave 4 = " + F(Q[4].p + s*1.618*w1), "البديل: الموجة 5 بتمتد: 1.618 × موجة 1 من نهاية 4 = " + F(Q[4].p + s*1.618*w1))]);
      rows.push(["3", Lg("Complex: the correction turns into W-X-Y (sideways, longer in time)", "المركب: التصحيح يبقى W-X-Y (عرضي وأطول في الوقت)")]);
    } else if (name){ const sp = EW_SHAPE_PTS[name], Q = z.slice(-sp[0]), s = Q[Q.length-1].p < Q[0].p ? -1 : 1, size = Math.abs(Q[Q.length-1].p - Q[0].p), fam = EW_FAMILY(name);
      rows.push(["1", Lg("Primary: the correction is done → new move against it (" + (s < 0 ? "up" : "down") + "); wrong past " + F(last.p), "الأساسي: التصحيح خلص ← حركة جديدة عكسه (" + (s < 0 ? "صعود" : "هبوط") + ")؛ يبوظ لو كسر " + F(last.p))]);
      if (fam === "tri"){ const wide = Math.abs(Q[1].p - Q[2].p), th = last.p - s*wide; rows.push(["2", Lg("Triangle = wave 4 or B: thrust after E ≈ its widest part → " + F(th), "المثلث = موجة 4 أو B: اندفاعة بعد E ≈ أوسع جزء فيه ← " + F(th))]); }
      else rows.push(["2", Lg("Alternate: it goes on as W-X-Y: after an X bounce, Y ≈ W (" + F(size) + ") → " + F(last.p + s*size), "البديل: يكمل W-X-Y: بعد ارتداد X، الـ Y ≈ W (" + F(size) + ") ← " + F(last.p + s*size))]);
      rows.push(["3", fam === "combo" ? Lg("Complex: one more X + Z = triple (W-X-Y-X-Z), the longest allowed", "المركب: X كمان + Z = ثلاثي (W-X-Y-X-Z) وده أطول شكل مسموح")
        : Lg("Complex: it was wave A only: B then C still to come", "المركب: دي كانت موجة A بس: لسه B و C")]);
    } else { const s = last.p > z[z.length-2].p ? 1 : -1, leg = Math.abs(last.p - z[z.length-2].p);
      rows.push(["1", Lg("Primary: the newest leg is wave 1 (or A): pullback to 50–61.8 % = " + F(last.p - s*.5*leg) + " – " + F(last.p - s*.618*leg), "الأساسي: آخر موجة هي 1 (أو A): تصحيح لـ 50–61.8 % = " + F(last.p - s*.5*leg) + " – " + F(last.p - s*.618*leg))]);
      rows.push(["2", Lg("Alternate: it was wave C ending a correction → trend resumes the other way", "البديل: كانت موجة C بتقفل تصحيح ← الاتجاه يرجع عكسها")]); }
    const H = this.ewHistShapes(), cnt = {}; H.forEach(s => { const k = EWShape_AR_OR_EN(s.name); cnt[k] = (cnt[k] || 0) + 1; });
    const hist = Object.keys(cnt).map(k => k + (cnt[k] > 1 ? " ×" + cnt[k] : "")).join(" · ");
    return {now, rows, hist};
  },
  ewScenBox(c){   // under the frame box (top right); × closes it, key E opens it again
    if (!CandleChart.scenOn) return; const S = this.ewScenarios(); if (!S) return;
    const PR = this.PR, y0 = (this._mtfBottom || 0) + 6, W = Math.min(PR*0.55, 430), lh = 12, x0 = PR - W - 4;
    c.save(); c.font = "10px sans-serif"; c.textAlign = "left"; c.textBaseline = "top";
    const wrap = t => { const out = []; let cur = ""; t.split(" ").forEach(w => { const nx = cur ? cur + " " + w : w; if (c.measureText(nx).width > W - 26 && cur){ out.push(cur); cur = w; } else cur = nx; }); if (cur) out.push(cur); return out; };
    const body = []; body.push(["#c9d1d9", Lg("Now: ", "دلوقتي: ") + S.now]);
    S.rows.forEach(([t, s]) => wrap(s).forEach((l, i) => body.push([t === "1" ? "#0ecb81" : t === "2" ? "#f0b90b" : "#b57cff", (i ? "   " : t + ") ") + l])));
    if (S.hist) wrap(Lg("Shapes on this chart (H): ", "الأشكال على الشارت (H): ") + S.hist).forEach(l => body.push(["#8a94a3", l]));
    body.push(["#6b7480", Lg("Rules as scenarios, not forecasts; not tested.", "قواعد في شكل سيناريوهات، مش توقع؛ مش متختبرة.")]);
    const H = 16 + body.length*lh;
    c.globalAlpha = .86; c.fillStyle = "#0b0e11"; c.fillRect(x0, y0, W, H); c.globalAlpha = 1; c.strokeStyle = "#2b3139"; c.strokeRect(x0 + .5, y0 + .5, W - 1, H - 1);
    c.fillStyle = "#f0b90b"; c.font = "bold 10px sans-serif"; c.fillText(Lg("Elliott · scenarios (E)", "إليوت · السيناريوهات (E)"), x0 + 5, y0 + 3);
    c.font = "bold 13px sans-serif"; c.fillStyle = "#c5ccd6"; c.textAlign = "center"; c.fillText("×", x0 + W - 9, y0 + 1); c.textAlign = "left";
    (this._boxX = this._boxX || []).push({x: x0 + W - 17, y: y0, w: 17, h: 15, fn: () => { CandleChart.scenOn = false; }});
    c.font = "10px sans-serif"; body.forEach(([col, t], i) => { c.fillStyle = col; c.fillText(t, x0 + 5, y0 + 16 + i*lh); });
    c.restore();
  }
});
/* EWSCEN-END */
function schoolCall(d, school){   // mirrors modules/school_calls.py: Elliott golden zone (0.618-0.786 of the last leg) / Gann 1x1 cross from the newest swing; target 1.5 R
  const n = d.length; if (n < 60) return null; const z = harmZigzag(d, zzDev(d, 4, 0.002, 0.04), 3); if (!z.length) return null;
  const close = d[n-1].c, mk = (side, entry, stop, why) => { const r = Math.abs(entry - stop); if (!(r > 0) || (side === "long" ? !(stop < entry) : !(stop > entry))) return null;
    return {dir:side, entry, stop, tps:[side === "long" ? entry + 1.5*r : entry - 1.5*r], why}; };
  if (school === "elliott"){ if (z.length < 2) return null; const a = z[z.length-2], b = z[z.length-1], leg = b.p - a.p; if (!leg) return null;
    for (let j = b.i + 1; j < n; j++){ if (leg > 0 ? d[j].l <= a.p : d[j].h >= a.p) return null; }
    const r = (b.p - close)/leg; if (r < .618*.97 || r > .786*1.03) return null;
    return mk(leg > 0 ? "long" : "short", close, leg > 0 ? a.p - .02*Math.abs(leg) : a.p + .02*Math.abs(leg), Lg("golden zone ", "منطقة ذهبية ") + r.toFixed(3)); }
  if (school === "gann"){ const m = Math.min(50, n); let s = 0; for (let k = n - m; k < n; k++) s += d[k].h - d[k].l; const u = s/m; if (!(u > 0)) return null;
    for (const q of z.slice(-2).reverse()){ const up = q.k === "L", line = j => up ? q.p + u*(j - q.i) : q.p - u*(j - q.i);
      for (let j = Math.max(q.i + 1, n - 3); j < n; j++){ if (j - 1 <= q.i) continue; const pv = d[j-1].c, nw = d[j].c;
        if (up && pv < line(j-1) && nw > line(j) && close > line(n-1)) return mk("long", close, q.p, Lg("close back above the 1x1 from the low", "إغلاق فوق زاوية 1x1 من القاع"));
        if (!up && pv > line(j-1) && nw < line(j) && close < line(n-1)) return mk("short", close, q.p, Lg("close back below the 1x1 from the high", "إغلاق تحت زاوية 1x1 من القمة")); } } }
  return null;
}
