/* PLAN-LOCK-BEGIN (owner 2026-12-07: "the setup box and its entry / SL / TP lines flip SHORT <-> LONG from moment to moment").
   Cause: the plans were decided on the FORMING candle (its close moves on every tick, so a strategy re-ran and could point the other
   way a second later) and the scanner plan on a chart was replaced on every data push. Two rules here:
   1) closed candles only: the chart strategies that draw a trade plan (Elliott / Gann call, harmonic, Kill Zone Sniper, 2.6, BPR in
      21gz) run on the candles WITHOUT the forming one, so within one candle the direction and levels cannot change;
   2) PlanLock: a plan on a chart (key symbol | timeframe, plan id = side + levels) stays frozen until its stop or last target is
      touched by a closed candle, or a NEWER closed candle brings a new plan. The other side needs HOLD closed candles first
      (hysteresis), so it never flip-flops. Kept in localStorage, so a rerun / page rebuild / data refresh shows the same plan. */
const PlanLock = {
  HOLD:3, EXP:48, K:LS+"_plock", m:store.get(LS+"_plock", {}),
  side(o){ const d = o && (o.dir != null ? o.dir : o.direction); return d === "bullish" || d === "long" || d === "buy" || d === "bull" || d === 1 ? 1 : d === "bearish" || d === "short" || d === "sell" || d === "bear" || d === -1 ? -1 : 0; },
  lv(o){ return o && o.plan ? o.plan : o; },
  id(o){ const p = this.lv(o); return this.side(o) + "|" + [p.entry, p.stop].concat(p.tps || []).map(v => (+v).toPrecision(8)).join("|"); },
  ok(o){ const p = this.lv(o), s = this.side(o); return !!(p && s && planOk(p, s > 0 ? "bullish" : "bearish")); },
  ms(tf){ return (TFSEC[tf] || TFSEC[String(tf || "").toUpperCase()] || 3600)*1000; },
  lastClosed(tf, dc){ const ms = this.ms(tf); return dc && dc.length ? dc[dc.length-1].t : Math.floor(Date.now()/ms)*ms - ms; },   // open time of the newest CLOSED candle (dc = closed candles)
  ended(o, bar, dc){   // "sl" / "tp" when a closed candle after the plan's bar touched the stop or the last target, else ""
    const p = this.lv(o), s = this.side(o), tp = (p.tps || []).length ? p.tps[p.tps.length-1] : null; if (!dc) return "";
    for (let i = 0; i < dc.length; i++){ const k = dc[i]; if (!(k.t > bar)) continue;
      if (s > 0 ? k.l <= p.stop : k.h >= p.stop) return "sl"; if (tp != null && (s > 0 ? k.h >= tp : k.l <= tp)) return "tp"; }
    return ""; },
  save(){ const ks = Object.keys(this.m); if (ks.length > 300) ks.sort((a, b) => this.m[a].bar - this.m[b].bar).slice(0, ks.length - 300).forEach(k => delete this.m[k]);
    store.set(this.K, this.m); },
  put(key, o, bar){ if (!o || !this.ok(o)) return o; this.m[key] = {o, bar:+bar || 0, id:this.id(o)}; this.save(); return o; },   // a plan the user picked (click): shown at once, then frozen like any other
  hold(key, fresh, bar, dc, tf){   // fresh = the plan the source gives NOW, decided on closed candles dc (null = none); bar = its closed candle's open time
    const L = this.m[key], ms = this.ms(tf), now = +bar || this.lastClosed(tf, dc);
    let keep = L && !this.ended(L.o, L.bar, dc) && now - L.bar <= this.EXP*ms ? L : null;
    if (fresh && this.ok(fresh)){ const id = this.id(fresh);
      if (!keep) keep = {o:fresh, bar:now, id};
      else if (keep.id === id) keep = {o:fresh, bar:keep.bar, id};   // the same plan: newer extras (score, tags), the levels do not move
      else if (now > keep.bar && (this.side(fresh) === this.side(keep.o) || now - keep.bar >= this.HOLD*ms)) keep = {o:fresh, bar:now, id}; }   // a newer closed candle; the other side only after HOLD candles
    if (keep !== L){ if (keep) this.m[key] = keep; else delete this.m[key]; this.save(); }
    return keep ? keep.o : null; },
  scan(sym, tf, d){   // the server scanner's plan for this chart, through the lock (same filters as before: plan on the right side, class filters)
    const sc = CFG.scan && CFG.scan[sym] && CFG.scan[sym][tf], fresh = sc && planOk(sc.plan, sc.dir) && passFilters(sc.dir, sc.ttype) ? sc : null;
    return this.hold(sym + "|" + tf, fresh, fresh && fresh.bar, d && d.length ? d.slice(0, -1) : null, tf); }   // d = the chart's candles, the last one still forming
};
{ const P = CandleChart.prototype, closed = fn => { const f = P[fn]; if (typeof f !== "function") return;   // run fn on the closed candles only (same indices: the forming bar is the last one)
    P[fn] = function(...a){ const full = this.data; if (!full || full.length < 2) return f.apply(this, a); this.data = full.slice(0, -1); try { return f.apply(this, a); } finally { this.data = full; } }; };
  ["paintSchoolTrade", "paintHarm", "kzsCalc", "paintS26"].forEach(closed);
  PlanLock.closed = closed;   // 21gz uses it for bprCalc (defined after this part)
  const sd = P.setData; if (typeof sd === "function") P.setData = function(...a){ const r = sd.apply(this, a);   // new candles: a frozen plan whose stop / target was hit gives way
    try { const k = this.sym + "|" + this.tf, L = PlanLock.m[k]; if (L && this.overlay === L.o && PlanLock.ended(L.o, L.bar, this.data.slice(0, -1))) this.overlay = PlanLock.scan(this.sym, this.tf, this.data); } catch(e){}
    return r; }; }
/* PLAN-LOCK-END */
