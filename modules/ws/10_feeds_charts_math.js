"use strict";
const CFG = __CONFIG__;
/* M1 1.3: timers that only repaint the screen skip while the browser tab is hidden; each skipped one runs once when the tab is shown again */
const VIS_MISSED = new Set(), visOnly = fn => () => { if (document.hidden){ VIS_MISSED.add(fn); return; } fn(); };
document.addEventListener("visibilitychange", () => { if (document.hidden) return; const a = [...VIS_MISSED]; VIS_MISSED.clear(); a.forEach(f => { try { f(); } catch(e){} }); });
/* blink diagnostics (console only, no UI): a page load line says whether Streamlit re-created this iframe; a long-task line says the main thread was blocked (>120 ms) */
try { const k = "xpix_loads", a = JSON.parse(localStorage.getItem(k) || "[]"); a.push(Date.now()); localStorage.setItem(k, JSON.stringify(a.slice(-20)));
  console.info("[XPIX] page load #" + a.length + (a.length > 1 ? " (" + Math.round((a[a.length-1] - a[a.length-2])/1000) + " s after the previous load)" : " (first)")); } catch(e){}
try { new PerformanceObserver(l => l.getEntries().forEach(e => { if (e.duration > 120) console.info("[XPIX] long task " + Math.round(e.duration) + " ms at t=" + Math.round(e.startTime/1000) + " s"); })).observe({entryTypes:["longtask"]}); } catch(e){}
const API = CFG.apiBase || "https://www.okx.com";
const WSB = CFG.wsBase || "wss://ws.okx.com/ws/v5";   // OKX retires WebSocket port 8443 on 2026-10-31: standard TLS port 443
const SYMS = CFG.symbols.slice();
const LS = CFG.solo === "radar" ? "ai_ws_radar" : CFG.solo === "spot" ? "ai_ws_spot_v1" : CFG.solo ? "ai_ws_solo" : "ai_ws_v5";   // spot = the Spot page chart (full app, own layout; was a text replace that stopped matching and wrote the Workspace layout)   // radar = the Radar page grid (modules/ws/24f_radar.js)   // solo = the chart-only widget on the RSI page: its own saved layout, never the Workspace one
// Auto-Center is a per-tab choice: kept in sessionStorage, not in the shared state (other tabs and browsers were inheriting it)
const acGet = () => { try { return sessionStorage.getItem("ai_ac") === "1"; } catch(e){ return false; } };   // OFF by default (free chart, like TradingView): with it on, every live tick and every data load re-centres the view on the latest candle and undoes a manual pan. The ⊙ button turns it on; the STANDARD layout charts start with it on (state.ac)
const acSet = v => { try { sessionStorage.setItem("ai_ac", v ? "1" : "0"); } catch(e){} };
/* ?ws_reset=1 on the page link = clear this browser's saved Workspace (layout, widget settings, drawings); the journal is kept */
try { const q = new URLSearchParams(window.parent.location.search); if (q.get("ws_reset") === "1"){
  Object.keys(localStorage).filter(k => k.startsWith(LS) && !/journal|_jset/i.test(k)).forEach(k => localStorage.removeItem(k));
  q.delete("ws_reset"); const u = window.parent.location.pathname + (q.toString() ? "?" + q : ""); window.parent.history.replaceState(null, "", u); } } catch(e){}
/* Live CFD quotes for forex / metals / indices / commodities: Finnhub's websocket with OANDA symbols. Runs only when the owner set
   FINNHUB_WS_TOKEN in Streamlit Secrets (the browser sees that key, so use a separate free key for it). [id, label, category, Yahoo twin]
   Whether every symbol streams on Finnhub's FREE plan is not verified - rows without ticks stay at "…". */
const FH_LIST = [["EUR_USD","EUR/USD","Forex","EURUSD=X"],["GBP_USD","GBP/USD","Forex","GBPUSD=X"],["USD_JPY","USD/JPY","Forex","USDJPY=X"],["AUD_USD","AUD/USD","Forex","AUDUSD=X"],["USD_CAD","USD/CAD","Forex","USDCAD=X"],["USD_CHF","USD/CHF","Forex","USDCHF=X"],["NZD_USD","NZD/USD","Forex","NZDUSD=X"],["EUR_GBP","EUR/GBP","Forex","EURGBP=X"],["EUR_JPY","EUR/JPY","Forex","EURJPY=X"],["GBP_JPY","GBP/JPY","Forex","GBPJPY=X"],
  ["XAU_USD","Gold XAU/USD","Metals","GC=F"],["XAG_USD","Silver XAG/USD","Metals","SI=F"],["XPT_USD","Platinum","Metals",""],["XCU_USD","Copper","Metals","HG=F"],
  ["SPX500_USD","S&P 500","Indices","^GSPC"],["NAS100_USD","Nasdaq 100","Indices","^NDX"],["US30_USD","Dow 30","Indices","^DJI"],["DE30_EUR","DAX","Indices","^GDAXI"],["UK100_GBP","FTSE 100","Indices","^FTSE"],["JP225_USD","Nikkei 225","Indices","^N225"],["HK33_HKD","Hang Seng","Indices","^HSI"],
  ["WTICO_USD","WTI crude","Oil & Gas","CL=F"],["BCO_USD","Brent crude","Oil & Gas","BZ=F"],["NATGAS_USD","Natural gas","Oil & Gas","NG=F"],["WHEAT_USD","Wheat","Commodities","ZW=F"],["CORN_USD","Corn","Commodities","ZC=F"],["SUGAR_USD","Sugar","Commodities","SB=F"]]
  .map(([id, label, cat, y]) => ({id:"FH:"+id, sym:"OANDA:"+id, label, cat, y:y ? "Y:"+y : ""}));
const FH_MAP = Object.fromEntries(FH_LIST.map(x => [x.id, x]));
const FH_HL = {"FH:EUR_USD":"EUR","FH:GBP_USD":"GBP","FH:USD_JPY":"JPY","FH:XAU_USD":"GOLD","FH:XAG_USD":"SILVER","FH:XPT_USD":"PLATINUM","FH:XCU_USD":"COPPER","FH:SPX500_USD":"SP500","FH:NAS100_USD":"XYZ100","FH:JP225_USD":"JP225","FH:WTICO_USD":"CL","FH:BCO_USD":"BRENTOIL","FH:NATGAS_USD":"NATGAS"};
const fhDup = id => FH_HL[id] && HL.q["HL:xyz:"+FH_HL[id]];   // same market already listed from Hyperliquid
// forex / CFD weekend: Friday 17:00 -> Sunday 17:00 New York time, OANDA sends no ticks
const fxClosed = () => { const p = new Intl.DateTimeFormat("en-US", {timeZone:"America/New_York", weekday:"short", hour:"numeric", hour12:false}).formatToParts(new Date()), d = p.find(x => x.type === "weekday").value, h = +p.find(x => x.type === "hour").value % 24;
  return d === "Sat" || (d === "Fri" && h >= 17) || (d === "Sun" && h < 17); };
const FH = {q:{}, state:"off", ws:null, wait:5000,
  start(){ if (!CFG.fhToken || this.ws) return; let ws; try { ws = new WebSocket("wss://ws.finnhub.io?token="+encodeURIComponent(CFG.fhToken)); } catch(e){ this.state = "error"; return; }
    this.ws = ws; this.state = "connecting";
    ws.onopen = () => { this.state = "live"; this.wait = 5000; FH_LIST.forEach(x => ws.send(JSON.stringify({type:"subscribe", symbol:x.sym}))); };
    ws.onmessage = ev => { let m; try { m = JSON.parse(ev.data); } catch(e){ return; } if (m.type === "error"){ this.state = "error: "+(m.msg || ""); return; } if (m.type !== "trade" || !Array.isArray(m.data)) return;
      m.data.forEach(t => { const id = "FH:"+String(t.s || "").replace(/^OANDA:/, ""); if (FH_MAP[id] && +t.p > 0) this.q[id] = {last:+t.p, t:+t.t || Date.now()}; }); };
    ws.onclose = () => { this.ws = null; if (this.state !== "off"){ this.state = "reconnecting"; setTimeout(() => this.start(), this.wait); this.wait = Math.min(60000, this.wait*2); } };
    ws.onerror = () => { try { ws.close(); } catch(e){} }; },
  // change % reference = the previous daily close of the Yahoo twin when the page embedded it, otherwise unknown (no fake 0%)
  ref(x){ const D = x.y && YF[x.y] && YF[x.y]["1d"]; return D && D.length > 1 ? D[D.length-2][4] : 0; }
};
/* Hyperliquid (public API, no key, real time): the "xyz" builder dex lists TradFi perps - gold / silver / platinum / palladium /
   copper, WTI / Brent / gas / heating oil, S&P 500 / Nasdaq 100 / Nikkei / KOSPI, EUR / GBP / JPY, TLT and ~100 stocks.
   Ids are "HL:xyz:GOLD". These are PERPETUAL prices (track the market via an oracle; can differ slightly from spot / futures,
   and they trade 24/7 including when the underlying market is closed). Live mids from the allMids websocket; prev-day price,
   volume and the market list from metaAndAssetCtxs every 30 s (also the fallback when the socket is down). */
const HL_API = CFG.hlApi || "https://api.hyperliquid.xyz", HL_DEX = "xyz";
const HL_CAT = {GOLD:"Metals",SILVER:"Metals",PLATINUM:"Metals",PALLADIUM:"Metals",COPPER:"Metals",CL:"Oil & Gas",BRENTOIL:"Oil & Gas",NATGAS:"Oil & Gas",HO:"Oil & Gas",
  SP500:"Indices",XYZ100:"Indices",JP225:"Indices",KR200:"Indices",EUR:"Forex",GBP:"Forex",JPY:"Forex",AUD:"Forex",CAD:"Forex",CHF:"Forex",TLT:"Bonds"};
const HL_LBL = {GOLD:"Gold",SILVER:"Silver",PLATINUM:"Platinum",PALLADIUM:"Palladium",COPPER:"Copper",CL:"WTI crude",BRENTOIL:"Brent crude",NATGAS:"Natural gas",HO:"Heating oil",
  SP500:"S&P 500",XYZ100:"Nasdaq 100 (XYZ100)",JP225:"Nikkei 225",KR200:"KOSPI 200",EUR:"EUR/USD",GBP:"GBP/USD",JPY:"USD/JPY",AUD:"AUD/USD",CAD:"USD/CAD",CHF:"USD/CHF",TLT:"US 20Y+ bonds (TLT)"};
const hlBase = id => String(id).replace(/^HL:/, "").split(":").pop(), hlCoin = id => String(id).replace(/^HL:/, "");
const hlCat = id => HL_CAT[hlBase(id)] || "Stocks", hlLabel = id => HL_LBL[hlBase(id)] || hlBase(id);
const HL = {q:{}, list:[], state:"off", ws:null, wait:3000, t:0, tr:{}, trSub:new Set(),
  /* one shared path for every /info call: identical calls share a short cache and one in-flight request, and a 429 stops ALL calls for a while (Retry-After, capped) instead of every widget retrying */
  cache:new Map(), inflight:new Map(), cool:0,
  async post(body, ttl){ const key = JSON.stringify(body), now = Date.now();   // ttl = how long an identical answer is reused (default 1.5 s; the candle polls pass more)
    if (now < this.cool) throw new Error("Hyperliquid rate limit: waiting before retry");
    const hit = this.cache.get(key); if (hit && now - hit.t < (ttl || 1500)) return hit.v;
    if (this.inflight.has(key)) return this.inflight.get(key);
    const p = (async () => { try { const r = await fetch(HL_API+"/info", {method:"POST", headers:{"Content-Type":"application/json"}, body:key});
        if (r.status === 429){ const ra = +r.headers.get("Retry-After") || 0, wait = Math.min(60000, Math.max(15000, ra*1000)); this.cool = Date.now() + wait + Math.random()*2000; throw new Error("Hyperliquid HTTP 429"); }
        if (!r.ok) throw new Error("Hyperliquid HTTP "+r.status);
        const v = await r.json(); this.cache.set(key, {t:Date.now(), v}); return v; } finally { this.inflight.delete(key); } })();
    this.inflight.set(key, p); return p; },
  /* trades: the REST recentTrades call gives only the last ~10 prints (~20 s on gold), so the footprint / tape stayed almost empty.
     A "trades" subscription on the same socket keeps a rolling buffer (newest first, like OKX) of every print since the chart opened (2026-10-22). */
  trSend(coin){ try { this.ws && this.ws.send(JSON.stringify({method:"subscribe", subscription:{type:"trades", coin}})); } catch(e){} },
  trPush(x){ if (!x || !x.coin) return; const b = this.tr[x.coin] = this.tr[x.coin] || {ids:new Set(), rows:[]}, id = String(x.tid || x.hash || x.time);
    if (b.ids.has(id)) return; b.ids.add(id); b.rows.push({tradeId:id, ts:String(x.time), px:String(x.px), sz:String(x.sz), side:x.side === "B" ? "buy" : "sell"});
    if (b.rows.length > 600){ b.rows.sort((p, q) => +q.ts - +p.ts); b.rows.length = 400; b.ids = new Set(b.rows.map(r => r.tradeId)); } },
  /* M1 1.4: a coin nobody asked about for 60 s is unsubscribed and its buffer dropped (charts call trades() on every poll; there is no close hook) */
  trAsk:{}, trSweep(){ const now = Date.now(); this.trSub.forEach(c => { if (now - (this.trAsk[c] || 0) > 60000){ this.trSub.delete(c); delete this.tr[c]; delete this.trAsk[c];
    try { this.ws && this.ws.send(JSON.stringify({method:"unsubscribe", subscription:{type:"trades", coin:c}})); } catch(e){} } }); },
  async trades(coin){ this.trAsk[coin] = Date.now(); if (!this.trSub.has(coin)){ this.trSub.add(coin); this.start(); this.trSend(coin); }
    const b = this.tr[coin], sd = this.seedT = this.seedT || {}; if ((!b || b.rows.length < 10) && Date.now() - (sd[coin] || 0) > 4000){ sd[coin] = Date.now(); const t = await this.post({type:"recentTrades", coin}); (t || []).forEach(x => this.trPush(x)); }   // REST seed at most every 4 s per coin (it costs ~20 of the 1200 request weight per minute; the socket fills the buffer on its own)   // seed / socket down: REST
    return (this.tr[coin] || {rows:[]}).rows.slice().sort((p, q) => +q.ts - +p.ts).slice(0, 300); },
  async ctx(){ const [meta, ctxs] = await this.post({type:"metaAndAssetCtxs", dex:HL_DEX}); const L = [];
    (meta.universe || []).forEach((u, i) => { const c = ctxs[i] || {}, id = "HL:"+u.name, px = +(c.midPx || c.markPx), vol = +c.dayNtlVlm || 0, oi = +c.openInterest || 0;
      if (u.isDelisted || !(px > 0) || (!vol && !oi)) return;
      const o = this.q[id] = Object.assign(this.q[id] || {}, {open:+c.prevDayPx || 0, vol}); if (!o.last || !this.ws) o.last = px; L.push({id, vol, cat:hlCat(id)}); });
    this.list = L; this.t = Date.now(); },
  start(){ if (this.on) return; this.on = true; this.state = "connecting";
    const poll = async () => { this.trSweep(); try { await this.ctx(); if (this.state !== "live") this.state = "rest"; } catch(e){ this.state = "error: "+(e.message || e); } setTimeout(poll, this.ws ? 30000 : 8000); };
    poll(); this.sock(); },
  sock(){ let ws; try { ws = new WebSocket(HL_API.replace(/^http/, "ws")+"/ws"); } catch(e){ return; }
    ws.onopen = () => { this.ws = ws; this.state = "live"; this.wait = 3000; clearInterval(this.ping); ws.send(JSON.stringify({method:"subscribe", subscription:{type:"allMids", dex:HL_DEX}})); this.trSub.forEach(c => this.trSend(c)); this.ping = setInterval(() => { try { ws.send(JSON.stringify({method:"ping"})); } catch(e){} }, 30000); };
    ws.onmessage = ev => { let m; try { m = JSON.parse(ev.data); } catch(e){ return; }
      if (m.channel === "trades" && Array.isArray(m.data)){ m.data.forEach(x => this.trPush(x)); return; }
      const mids = m.channel === "allMids" && m.data && m.data.mids; if (!mids) return;
      Object.entries(mids).forEach(([k, v]) => { const id = "HL:"+k; if (this.q[id] && +v > 0) this.q[id].last = +v; }); };
    ws.onclose = () => { this.ws = null; clearInterval(this.ping); if (this.state === "live") this.state = "rest"; setTimeout(() => this.sock(), this.wait + Math.random()*1000); this.wait = Math.min(30000, this.wait*2); };
    ws.onerror = () => { try { ws.close(); } catch(e){} }; }
};
// OKX timeframe -> Hyperliquid candle interval (bars Hyperliquid does not have -> clear error)
const HL_IV = {"1m":"1m","3m":"3m","5m":"5m","15m":"15m","30m":"30m","1H":"1h","2H":"2h","4H":"4h","8H":"8h","12Hutc":"12h","1D":"1d","1Dutc":"1d","3Dutc":"3d","1W":"1w","1Wutc":"1w","1M":"1M","1Mutc":"1M"};
const HL_MS = {"1m":6e4,"3m":18e4,"5m":3e5,"15m":9e5,"30m":18e5,"1h":36e5,"2h":72e5,"4h":144e5,"8h":288e5,"12h":432e5,"1d":864e5,"3d":2592e5,"1w":6048e5,"1M":2592e6};
/* Hyperliquid's l2Book answers only 20 levels a side (gold: about +-2 USD = +-0.05 %), so the order-flow heat map was a thin strip. l2Book also takes nSigFigs (5, 4, 3 = ticks of 10x each, still 20 levels a side), so the book is
   STITCHED: the native 20 levels, then the coarser ladders only BEYOND the finer one's edge (one coarse tick skipped, so nothing is counted twice), each coarse level spread over its range in fine steps (size / parts) so the
   heat map is continuous. Gold: about +-2000 USD with the nSigFigs 2 ladder (the sub-levels are <= 1 USD apart so the map has no stripes). Coarse ladders are reused for 4 s (weight 2 each). Answers in OKX's shape like the native call. */
async function hlWideBook(coin){
  const NS = [5, 4, 3, 2], CL = HL.coarse = HL.coarse || {};   // a coarse ladder that times out / is rate-limited falls back to its last good copy (< 2 min old): without it the snapshot had NO far walls and the map showed a black stripe until the next good one
  const rs = await Promise.all([HL.post({type:"l2Book", coin}), ...NS.map(async n => { const k = coin+"|"+n; try { const v = await HL.post({type:"l2Book", coin, nSigFigs:n}, 4000); if (v && v.levels) CL[k] = {t:Date.now(), v}; return v; } catch(e){ const c = CL[k]; return c && Date.now() - c.t < 120000 ? c.v : null; } })]);
  const base = rs[0], lv0 = (base && base.levels) || [[], []];
  const side = si => { const out = (lv0[si] || []).map(x => ({p:+x.px, q:+x.sz, n:+x.n || 0})); let fine = Infinity; for (let i = 1; i < out.length; i++){ const d = Math.abs(out[i].p - out[i-1].p); if (d > 1e-12 && d < fine) fine = d; }
    let edge = out.length ? out[out.length-1].p : null; if (edge == null) return out;
    for (const r of rs.slice(1)){ const L = ((r && r.levels && r.levels[si]) || []).map(x => ({p:+x.px, q:+x.sz, n:+x.n || 0})); if (L.length < 2) continue; const T = Math.abs(L[1].p - L[0].p); if (!(T > 0)) continue;
      const parts = isFinite(fine) ? Math.min(120, Math.max(1, Math.round(T/fine))) : 1, sub = T/parts;
      L.forEach(x => { for (let j = 0; j < parts; j++){ const pp = x.p + (j - (parts-1)/2)*sub*(si === 0 ? -1 : 1); if (si === 0 ? !(pp < edge) : !(pp > edge)) continue; out.push({p:+pp.toFixed(10), q:x.q/parts, n:Math.round(x.n/parts)}); } });   // cut per SUB-level at the finer ladder's edge: no coarse tick is thrown away, so there is no empty band at the junction of two ladders
      out.sort((u, v) => si === 0 ? v.p - u.p : u.p - v.p); edge = out[out.length-1].p; }
    return out; };
  const f = a => a.map(x => [String(x.p), String(x.q), "0", String(x.n || 0)]);
  return [{bids:f(side(0)), asks:f(side(1)), ts:String((base && base.time) || Date.now())}];
}
async function hlOkx(path){   // answers the OKX REST paths the widgets use, in OKX's shape, from Hyperliquid
  const q = new URLSearchParams(path.split("?")[1] || ""), id = q.get("instId"), coin = hlCoin(id);
  if (/\/market\/(history-)?candles/.test(path)){ const iv = HL_IV[q.get("bar")]; if (!iv) throw new Error("timeframe "+q.get("bar")+" not available on Hyperliquid");
    await clockReady(); const lim = Math.min(+q.get("limit") || 100, 1000), end = Math.floor(q.get("after") ? +q.get("after") - 1 : nowS()), start = Math.floor(end - lim*HL_MS[iv]);   // nowS() = the exchange's time (PC clock + measured skew): a PC clock that is hours behind used to ask Hyperliquid for OLD candles (owner 2026-11-05: gold charts ~90 below the live price)
    const poll = lim <= 5 && !q.get("after"), rows = await HL.post({type:"candleSnapshot", req:{coin, interval:iv, startTime:poll ? Math.floor(start/HL_MS[iv])*HL_MS[iv] : start, endTime:poll ? Math.floor(end/5000)*5000 : end}}, poll ? 5000 : 0);   // the live poll (3 bars): its time window is rounded so charts on the same symbol and timeframe send ONE identical request, reused for 5 s (a candle poll costs ~20 of Hyperliquid's 1200 request weight per minute)
    return (rows || []).map(k => [String(k.t), String(k.o), String(k.h), String(k.l), String(k.c), String(k.v), "0", "0", "1"]).reverse(); }
  if (/\/market\/ticker/.test(path)){ if (!HL.t) await HL.ctx(); const x = HL.q[id]; if (!x) throw new Error("unknown Hyperliquid market "+coin); return [{instId:id, last:String(x.last), open24h:String(x.open || x.last), vol24h:String(x.vol || 0)}]; }
  if (/\/market\/books/.test(path)){ const wide = /books-full/.test(path) || +q.get("sz") >= 100; if (wide) return hlWideBook(coin);
    const b = await HL.post({type:"l2Book", coin}), lv = (b && b.levels) || [[], []], f = a => a.map(x => [String(x.px), String(x.sz), "0", String(x.n || 0)]);
    return [{bids:f(lv[0] || []), asks:f(lv[1] || []), ts:String(b.time || Date.now())}]; }
  if (/\/market\/trades/.test(path)) return HL.trades(coin);   // newest first, like OKX (the old REST-only version returned oldest first and only ~10 prints)
  throw new Error("not available for Hyperliquid markets");
}
const TFSEC = {"5s":5,"15s":15,"30s":30,"1m":60,"5m":300,"15m":900,"30m":1800,"13m":780,"1H":3600,"2H":7200,"3H":10800,"4H":14400,"6H":21600,"7H":25200,"8H":28800,"12H":43200,"1D":86400,"3D":259200,"1W":604800,"1M":2592000};
/* OKX bar sizes: 2H is native; 6H / 12H / 3D / 1M use its UTC variants; 13m, 3H, 7H and 8H do not exist on OKX, so they are built from 1m / 1H candles (buckets aligned to the UTC epoch) */
const TF_OKX = {"2H":"2H","6H":"6Hutc","12H":"12Hutc","3D":"3Dutc","1M":"1Mutc"}, TF_AGG = {"13m":["1m",13],"3H":["1H",3],"7H":["1H",7],"8H":["1H",8]};
const okxBar = tf => TF_OKX[tf] || tf;
// the PC clock can be minutes off; candle times come from OKX, so the countdown uses OKX server time (offset measured against /public/time)
let SKEW = 0; const nowS = () => Math.round(Date.now() + SKEW);   // always a whole millisecond: Hyperliquid answers HTTP 422 to a fractional startTime / endTime
const HM_RAMP = [[0,[1,3,8]],[.1,[12,26,110]],[.2,[22,72,205]],[.32,[0,158,230]],[.43,[0,200,170]],[.54,[60,205,70]],[.65,[190,225,40]],[.75,[250,205,30]],[.84,[250,130,25]],[.92,[235,45,50]],[.97,[225,60,200]],[1,[255,245,250]]];   // many distinct bands: navy > blue > sky > teal > green > lime > yellow > orange > red > magenta > white
const hmRamp = t => { for (let q = 1; q < HM_RAMP.length; q++){ if (t <= HM_RAMP[q][0]){ const a = HM_RAMP[q-1], b = HM_RAMP[q], u = (t - a[0])/(b[0] - a[0] || 1); return "rgb("+Math.round(a[1][0] + (b[1][0]-a[1][0])*u)+","+Math.round(a[1][1] + (b[1][1]-a[1][1])*u)+","+Math.round(a[1][2] + (b[1][2]-a[1][2])*u)+")"; } } return "rgb(255,250,235)"; };
const hexRgb = h => [parseInt(h.slice(1,3),16), parseInt(h.slice(3,5),16), parseInt(h.slice(5,7),16)];   // "#rrggbb" -> [r,g,b]
const hmMix = (t, lo, hi) => "rgb("+Math.round(lo[0] + (hi[0]-lo[0])*t)+","+Math.round(lo[1] + (hi[1]-lo[1])*t)+","+Math.round(lo[2] + (hi[2]-lo[2])*t)+")";   // custom heat-map ramp: two colours (added 2026-10-19)
const candleRem = (lastT, tf) => { const ms = (TFSEC[tf] || 3600)*1000; let e = nowS() - lastT; if (e < 0) e = 0; return e < ms ? ms - e : ms - (e % ms); };   // ms until the next candle opens
const hexA = (h, a) => { const n = parseInt(h.slice(1), 16); return "rgba("+(n>>16&255)+","+(n>>8&255)+","+(n&255)+","+a+")"; };
const HARM_TOL = 0.10;   // ratio tolerance: 6 % found almost nothing on live-like bars (60 random walks: 1 chart); 10 % still needs a clean X-A-B-C-D shape. Chart only: the lab's Python finder keeps TOL 0.06 until the lab is moved.
const HARM_RULES = {
  "Gartley":{b:[.618,.618],c:[.382,.886],d:[.786,.786]}, "Bat":{b:[.382,.5],c:[.382,.886],d:[.886,.886]},
  "Butterfly":{b:[.786,.786],c:[.382,.886],d:[1.272,1.618]}, "Crab":{b:[.382,.618],c:[.382,.886],d:[1.618,1.618]},
  "Cypher":{b:[.382,.618],cx:[1.272,1.414],d:[.786,.786]},
  "DeepCrab":{b:[.886,.886],c:[.382,.886],d:[1.618,1.618]}, "AltBat":{b:[.3,.382],c:[.382,.886],d:[1.13,1.13]},   // added 2026-12-03, last in the order (same as harmonic.py)
  "Shark":{b:[.382,.618],cb:[1.13,1.618],d:[.886,1.13],bc:[1.618,2.24]}};   // Shark (Carney): C past A, D 0.886-1.13 of XC and 1.618-2.24 x BC
const HARM_3D = {r:[.618,.786], e:[1.272,1.618]};   // Three Drives: corrections 0.618-0.786, drives 1.272-1.618 (harmonic.three_drives)
const HARM_STOP_PAST_D = {Butterfly:1, Crab:1, DeepCrab:1, AltBat:1, Shark:1, ThreeDrives:1, ABCD:1, FiveO:1};
const HARM_ABCD = {bc:[.382,.886], cd:[1.13,2.618], eq:[1,1]}, HARM_5O = {ab:[1.13,1.618], bc:[1.618,2.24], d:[.5,.5]};   // harmonic.abcd / five_o
function harmDone(name, sgn, w){   // plan for the 4- / 6-pivot patterns: entry at the last pivot, stop 0.1 x the first leg past it, targets 0.382 / 0.618 of the last leg and its start
  const v = w.map(q => q.p), D = v[v.length-1], st = v[v.length-2], leg = Math.abs(st - D), sp = Math.abs(v[1] - v[0]) || leg, stop = D - sgn*0.1*sp, tps = [D + sgn*.382*leg, D + sgn*.618*leg, st];
  return {name, dir:sgn > 0 ? "bull" : "bear", state:"done", pts:w.map(q => ({i:q.i, p:q.p})), prz:{lo:D, hi:D, mid:D, pad:0},
    plan:{dir:sgn > 0 ? "long" : "short", entry:D, stop, tps, rr:Math.abs(tps[0]-D)/(Math.abs(D-stop) || 1e-9)}}; }
const harmIn = (v, r) => v >= r[0]*(1-HARM_TOL) && v <= r[1]*(1+HARM_TOL);
function harmCheck(X, A, B, C, D){   // mirrors modules/harmonic.py
  const xa = Math.abs(A-X), ab = Math.abs(A-B); if (xa <= 0 || ab <= 0) return null;
  const sg = A > X ? 1 : -1; if (!(sg*(B-X) > 0 && sg*(A-B) > 0)) return null;
  const b = ab/xa, cab = Math.abs(C-B)/ab;
  for (const [name, r] of Object.entries(HARM_RULES)){
    if (!harmIn(b, r.b)) continue;
    if (name === "Cypher"){ if (!(sg*(C-A) > 0)) continue; const xc = Math.abs(C-X); if (!harmIn(xc/xa, r.cx) || !harmIn(Math.abs(C-D)/xc, r.d)) continue; }
    else if (name === "Shark"){ if (!(sg*(C-A) > 0 && sg*(C-D) > 0)) continue; const xc = Math.abs(C-X), bc = Math.abs(C-B); if (!harmIn(bc/ab, r.cb) || !harmIn(Math.abs(C-D)/xc, r.d) || !harmIn(Math.abs(C-D)/bc, r.bc)) continue; }
    else { if (!(sg*(A-C) > 0 && sg*(C-B) > 0) || !harmIn(cab, r.c)) continue; if (!harmIn(Math.abs(A-D)/xa, r.d) || sg*(D-C) >= 0) continue; }
    return name;
  }
  return null;
}
function harmZigzag(d, dev, n){
  const piv = [];
  for (let i = n; i < d.length-n; i++){
    let mh = -Infinity, ml = Infinity; for (let k = i-n; k <= i+n; k++){ if (d[k].h > mh) mh = d[k].h; if (d[k].l < ml) ml = d[k].l; }
    if (d[i].h >= mh) piv.push({i, p:d[i].h, k:"H"}); else if (d[i].l <= ml) piv.push({i, p:d[i].l, k:"L"});
  }
  const out = [];
  for (const q of piv){
    const L = out[out.length-1];
    if (L && L.k === q.k){ if ((q.k === "H" && q.p > L.p) || (q.k === "L" && q.p < L.p)) out[out.length-1] = q; continue; }
    if (L && Math.abs(q.p-L.p)/L.p < dev) continue;
    out.push(q);
  }
  return out;
}
/* Harmonic patterns (Carney / Pesavento ratio definitions: Gartley, Bat, Butterfly, Crab, Cypher). A "completed" pattern has its D pivot; a "forming" one has X-A-B-C confirmed and projects the
   Potential Reversal Zone (PRZ) where D should print. PRZ = the XA-retracement level (or range) intersected with the BC projection range of the pattern; plan = entry at D / PRZ, stop beyond X
   (Gartley / Bat / Cypher) or beyond the PRZ (Butterfly / Crab), targets at 0.382 / 0.618 of the A-D leg and at A. These stop / target conventions are common practice, not a fixed standard. */
const HARM_BC = {"Gartley":[1.13,1.618], "Bat":[1.618,2.618], "Butterfly":[1.618,2.24], "Crab":[2.24,3.618], "DeepCrab":[2.24,3.618], "AltBat":[2.0,3.618]};
function harmPrz(name, X, A, B, C){
  const sg = A > X ? 1 : -1, xa = Math.abs(A-X), r = HARM_RULES[name];
  if (name === "Cypher"){ const xc = Math.abs(C-X), l = C - sg*r.d[0]*xc; return {lo:Math.min(l, l), hi:Math.max(l, l), mid:l, pad:.03*xa}; }
  if (name === "Shark"){ const xc = Math.abs(C-X), bcL = Math.abs(C-B), a1 = C - sg*r.d[0]*xc, a2 = C - sg*r.d[1]*xc, b1 = C - sg*r.bc[0]*bcL, b2 = C - sg*r.bc[1]*bcL;
    let lo = Math.max(Math.min(a1, a2), Math.min(b1, b2)), hi = Math.min(Math.max(a1, a2), Math.max(b1, b2)); if (lo > hi){ lo = Math.min(a1, a2); hi = Math.max(a1, a2); } return {lo, hi, mid:(lo+hi)/2, pad:0}; }
  let l1 = A - sg*r.d[0]*xa, l2 = A - sg*r.d[1]*xa; if (r.d[0] === r.d[1]){ l1 += .03*xa*sg; l2 -= .03*xa*sg; }   // single ratio -> +-3% of XA band
  let lo = Math.min(l1, l2), hi = Math.max(l1, l2); const bc = HARM_BC[name];
  if (bc){ const q1 = C - sg*bc[0]*Math.abs(C-B), q2 = C - sg*bc[1]*Math.abs(C-B), plo = Math.min(q1, q2), phi = Math.max(q1, q2), olo = Math.max(lo, plo), ohi = Math.min(hi, phi); if (olo <= ohi){ lo = olo; hi = ohi; } }
  return {lo, hi, mid:(lo+hi)/2, pad:0};
}
function harmPlan(name, X, A, C, D, prz){   // D = price where the trade is taken (D pivot, or the PRZ mid for a forming pattern). Same as harmonic.plan (Python)
  const sg = A > X ? 1 : -1, xa = Math.abs(A-X), far = sg > 0 ? Math.min(D, prz.lo) : Math.max(D, prz.hi);
  const stop = HARM_STOP_PAST_D[name] ? far - sg*0.1*xa : X - sg*0.02*xa, st = name === "Shark" ? C : A, ad = Math.abs(st-D);   // Shark: the last leg starts at C
  const tps = [D + sg*0.382*ad, D + sg*0.618*ad, st], risk = Math.abs(D-stop) || 1e-9;
  return {dir:sg > 0 ? "long" : "short", entry:D, stop, tps, rr:Math.abs(tps[0]-D)/risk};
}
function harmFilled(pl, d, from){   // true once price has traded at the entry since the pattern point; no fill = no trade, so no box
  for (let j = from; j < d.length; j++){ const b = d[j]; if (b.l <= pl.entry && b.h >= pl.entry) return true; }
  return false;
}
function harmHit(pl, d, from){   // true once a bar after the trade point touched the stop or the last target (the trade is over)
  const long_ = pl.dir === "long", lo = pl.stop, tp = pl.tps[2];
  for (let j = from + 1; j < d.length; j++){ const b = d[j]; if (long_ ? (b.l <= lo || b.h >= tp) : (b.h >= lo || b.l <= tp)) return true; }
  return false;
}
/* zigzag swing size from the market's own volatility: k x the average bar range (% of price) over the last 200 bars, clamped.
   A fixed % (was 1.2 % harmonic, 0.6 % Elliott) found nothing on calm markets / small timeframes (gold 5m bars move ~0.05 %). */
function zzDev(d, k, lo, hi){ const n = d.length, m = Math.min(200, n); if (!m) return lo; let s = 0;
  for (let i = n - m; i < n; i++){ const b = d[i]; s += (b.h - b.l)/(b.c || 1); }
  return Math.max(lo, Math.min(hi, k*s/m)); }
const HTF_CACHE = {};   // "SYMBOL|TF" -> {t, v, busy}: shared by every chart
function htfDir(rows, tf){   // EMA50 trend of one timeframe's candles: up / down when price and the EMA agree with a 10-bar slope, else flat
  if (!rows || rows.length < 60) return null; const k = 2/51; let e = rows[0].c; const ema = [];
  rows.forEach(r => { e = r.c*k + e*(1-k); ema.push(e); }); const n = rows.length - 1, c = rows[n].c, slope = ema[n] - ema[n-10];
  return {tf, dir: c > ema[n] && slope > 0 ? "up" : c < ema[n] && slope < 0 ? "down" : "flat"};
}
function harmFind(d, maxN){   // newest-first list of {name, dir, state:"done"|"forming", pts:[{i,p}] (5 for done, 4 for forming), prz, plan}
  const z = harmZigzag(d, zzDev(d, 4, 0.002, 0.04), 3), res = [], n = d.length; if (z.length < 4 || !n) return res; const last = d[n-1].c;
  for (let e = z.length; e >= 5 && res.length < maxN; e--){
    const w = z.slice(e-5, e), nm = harmCheck(w[0].p, w[1].p, w[2].p, w[3].p, w[4].p); if (!nm) continue;
    const prz = harmPrz(nm, w[0].p, w[1].p, w[2].p, w[3].p);
    res.push({name:nm, dir:w[1].p > w[0].p ? "bull" : "bear", state:"done", pts:w.map(q => ({i:q.i, p:q.p})), prz, plan:harmPlan(nm, w[0].p, w[1].p, w[3].p, w[4].p, prz)});
  }
  for (let e3 = z.length; e3 >= Math.max(6, z.length - 1) && res.length < maxN; e3--){   // Three Drives: six pivots ending at the newest pivot or the one before (harmonic.three_drives)
    const w6 = z.slice(e3-6, e3), v = w6.map(q => q.p), s3 = v[0] > v[1] ? 1 : -1, R = HARM_3D;
    const ok = s3*(v[2]-v[1]) > 0 && s3*(v[1]-v[3]) > 0 && s3*(v[4]-v[3]) > 0 && s3*(v[3]-v[5]) > 0 && s3*(v[2]-v[4]) >= 0
      && harmIn(Math.abs(v[2]-v[1])/Math.abs(v[0]-v[1]), R.r) && harmIn(Math.abs(v[2]-v[3])/Math.abs(v[2]-v[1]), R.e)
      && harmIn(Math.abs(v[4]-v[3])/Math.abs(v[2]-v[3]), R.r) && harmIn(Math.abs(v[4]-v[5])/Math.abs(v[4]-v[3]), R.e);
    if (ok){ const D3 = v[5], leg = Math.abs(v[4]-D3), sp = Math.abs(v[1]-v[0]), sgn = s3, stop = D3 - sgn*0.1*sp, tps = [D3 + sgn*.382*leg, D3 + sgn*.618*leg, v[4]];
      res.unshift({name:"ThreeDrives", dir:sgn > 0 ? "bull" : "bear", state:"done", pts:w6.map(q => ({i:q.i, p:q.p})), prz:{lo:D3, hi:D3, mid:D3, pad:0},
        plan:{dir:sgn > 0 ? "long" : "short", entry:D3, stop, tps, rr:Math.abs(tps[0]-D3)/(Math.abs(D3-stop) || 1e-9)}}); break; } }
  for (let e5 = z.length; e5 >= Math.max(6, z.length - 1) && res.length < maxN; e5--){   // 5-0 (harmonic.five_o)
    const w6 = z.slice(e5-6, e5), [P0, X5, A5, B5, C5, D5] = w6.map(q => q.p), s5 = A5 > X5 ? 1 : -1, R = HARM_5O;
    if (s5*(P0-X5) > 0 && s5*(X5-B5) > 0 && s5*(C5-A5) > 0 && s5*(C5-D5) > 0 && harmIn(Math.abs(A5-B5)/Math.abs(A5-X5), R.ab) && harmIn(Math.abs(C5-B5)/Math.abs(A5-B5), R.bc) && harmIn(Math.abs(C5-D5)/Math.abs(C5-B5), R.d)){
      res.push(harmDone("FiveO", s5, w6)); break; } }
  for (let e4 = z.length; e4 >= Math.max(4, z.length - 1) && res.length < maxN; e4--){   // AB=CD (harmonic.abcd)
    const w4 = z.slice(e4-4, e4), [A4, B4, C4, D4] = w4.map(q => q.p), s4 = A4 > B4 ? 1 : -1, R = HARM_ABCD, ab = Math.abs(A4-B4), bc = Math.abs(C4-B4), cd = Math.abs(C4-D4);
    if (s4*(A4-C4) > 0 && s4*(C4-B4) > 0 && s4*(B4-D4) > 0 && harmIn(bc/ab, R.bc) && harmIn(cd/bc, R.cd) && harmIn(cd/ab, R.eq)){ res.push(harmDone("ABCD", s4, w4)); break; } }
  const w = z.slice(-4), X = w[0].p, A = w[1].p, B = w[2].p, C = w[3].p, sg = A > X ? 1 : -1;   // forming: X-A-B-C confirmed, price heading for D
  if (sg*(B-X) > 0 && sg*(A-B) > 0 && sg*(A-C) > 0 && sg*(C-B) > 0 && n-1 - w[3].i <= 60){
    const xa = Math.abs(A-X), ab = Math.abs(A-B), b = ab/xa, cab = Math.abs(C-B)/ab;
    for (const [nm, r] of Object.entries(HARM_RULES)){
      if (!harmIn(b, r.b) || nm === "Shark") continue; if (nm === "Cypher"){ if (!(sg*(C-A) > 0) || !harmIn(Math.abs(C-X)/xa, r.cx)) continue; } else if (!harmIn(cab, r.c)) continue;
      const prz = harmPrz(nm, X, A, B, C), tgtSide = sg > 0 ? last >= prz.lo - .1*xa : last <= prz.hi + .1*xa;   // price has not blown through the zone
      if (tgtSide && (sg > 0 ? last < C : last > C)){ res.unshift({name:nm, dir:sg > 0 ? "bull" : "bear", state:"forming", pts:w.map(q => ({i:q.i, p:q.p})), prz, plan:harmPlan(nm, X, A, C, prz.mid, prz)}); break; }
    }
  }
  return res.slice(0, maxN);
}
/* Chart patterns: port of modules/patterns.py (keep both in sync; tests/test_chart_patterns_js_parity.py). Channels, wedges, triangles, head & shoulders,
   multiple tops / bottoms, trendline support / resistance. The buy / sell bias is the textbook one, NOT a tested edge. */
const CP_W = 100, CP_TOL = .6, CP_FLAT = 2;
const CP_NAMES = {cp_channel_up:["Channel up","قناة صاعدة","buy"], cp_channel_dn:["Channel down","قناة هابطة","sell"], cp_channel_h:["Range channel","قناة عرضية (رينج)",null],
  cp_wedge_up:["Rising wedge","وتد صاعد","sell"], cp_wedge_dn:["Falling wedge","وتد هابط","buy"], cp_tri_asc:["Ascending triangle","مثلث صاعد","buy"],
  cp_tri_desc:["Descending triangle","مثلث هابط","sell"], cp_tri_sym:["Symmetrical triangle","مثلث متماثل",null], cp_hs:["Head & shoulders","رأس وكتفين","sell"],
  cp_ihs:["Inverse head & shoulders","رأس وكتفين مقلوب","buy"], cp_multi_top:["Multiple top","قمة متعددة","sell"], cp_multi_bottom:["Multiple bottom","قاع متعدد","buy"],
  cp_tl_support:["Trendline support","دعم خط ترند","buy"], cp_tl_resist:["Trendline resistance","مقاومة خط ترند","sell"],
  cp_dbl_top:["Double top","قمة مزدوجة","sell"], cp_dbl_bottom:["Double bottom","قاع مزدوج","buy"], cp_flag_bull:["Bull flag","علم صاعد","buy"], cp_flag_bear:["Bear flag","علم هابط","sell"],
  cp_pennant_bull:["Bull pennant","بيننت صاعد","buy"], cp_pennant_bear:["Bear pennant","بيننت هابط","sell"], cp_cup_handle:["Cup and handle","كوب وهاندل","buy"], cp_round_bottom:["Rounding bottom","قاع دائري","buy"],
  cp_broadening:["Broadening (megaphone)","ميجافون (توسع)",null], cp_diamond_top:["Diamond top","قمة ماسية","sell"], cp_diamond_bottom:["Diamond bottom","قاع ماسي","buy"],
  cp_island_top:["Island reversal top","جزيرة انعكاس قمة","sell"], cp_island_bottom:["Island reversal bottom","جزيرة انعكاس قاع","buy"],
  cp_bump_top:["Bump-and-run top","قمة بامب آند رن","sell"], cp_bump_bottom:["Bump-and-run bottom","قاع بامب آند رن","buy"]};
function cpAtr(d, n){ n = n || 14; const out = []; let s = 0, tr = [];
  for (let i = 0; i < d.length; i++){ const b = d[i]; const t = i ? Math.max(b.h - b.l, Math.abs(b.h - d[i-1].c), Math.abs(b.l - d[i-1].c)) : b.h - b.l; tr.push(t); s += t; if (i >= n) s -= tr[i-n]; out.push(s/Math.min(i+1, n)); }
  return out; }
function cpFractal(d, n){ const out = [];
  for (let i = n; i < d.length - n; i++){ let H = true, L = true;
    for (let k = i - n; k <= i + n; k++){ if (k === i) continue; if (k < i ? d[k].h >= d[i].h : d[k].h > d[i].h) H = false; if (k < i ? d[k].l <= d[i].l : d[k].l < d[i].l) L = false; }
    if (H) out.push([i, d[i].h, "H"]); if (L) out.push([i, d[i].l, "L"]); }
  return out; }
function cpZigzag(d, a){ const zz = [];
  for (const [i, p, k] of cpFractal(d, 3)){ const L = zz[zz.length-1];
    if (L && L[2] === k){ if ((k === "H" && p > L[1]) || (k === "L" && p < L[1])) zz[zz.length-1] = [i, p, k]; continue; }
    if (L && Math.abs(p - L[1]) < 1.5*a[i]) continue; zz.push([i, p, k]); }
  return zz; }
function cpFit(pts){ if (pts.length === 2){ const k = (pts[1][1] - pts[0][1])/(pts[1][0] - pts[0][0]); return [k, pts[0][1] - k*pts[0][0]]; }
  const m = pts.length; let sx = 0, sy = 0, sxx = 0, sxy = 0; pts.forEach(([x, y]) => { sx += x; sy += y; sxx += x*x; sxy += x*y; });
  const k = (m*sxy - sx*sy)/(m*sxx - sx*sx); return [k, (sy - k*sx)/m]; }
function cpLine(d, piv, kind, atr){ const n = d.length;
  for (const m of [3, 2]){ const pts = piv.filter(q => q[2] === kind).slice(-m).map(q => [q[0], q[1]]); if (pts.length < m) continue;
    const [k, b] = cpFit(pts); if (Math.max(...pts.map(([i, p]) => Math.abs(p - (k*i + b)))) > CP_TOL*atr) continue;
    const i0 = pts[0][0]; let bad = false; for (let j = i0; j < n; j++){ const ln = k*j + b, bey = kind === "H" ? d[j].c - ln : ln - d[j].c; if (bey > CP_TOL*atr){ bad = true; break; } }
    if (!bad) return [k, b, i0]; }
  return null; }
function cpHs(d, atr, a){ const zz = cpZigzag(d, a), seq = zz.length && zz[zz.length-1][2] === "H" ? zz.slice(-5) : zz.slice(-6, -1);
  if (seq.length < 5 || seq.map(q => q[2]).join("") !== "HLHLH") return null;
  const [[i1, ls], [j1, n1], [i2, hd], [j2, n2], [i3, rs]] = seq, neck = i => n1 + (n2 - n1)*(i - j1)/(j2 - j1), height = hd - neck(i2), last = d.length - 1;
  if (!(hd - Math.max(ls, rs) >= .5*atr && Math.abs(ls - rs) <= Math.max(atr, .25*height) && height > 0 && last - i3 <= 25 && d[last].c > neck(last) - atr)) return null;
  return [[i1, ls, i2, hd], [i2, hd, i3, rs], [j1, n1, last, neck(last)]]; }
function cpArg(d, f, a, b, mx){ let k = a; for (let i = a + 1; i < b; i++){ const v = d[i][f]; if (mx ? v > d[k][f] : v < d[k][f]) k = i; } return k; }   // first max / min, like numpy argmax
function cpDouble(d, zz, atr, kind){ let t = -1; for (let j = 2; j < zz.length; j++) if (zz[j][2] === kind) t = j; if (t < 0) return null;
  const [i0, p0] = zz[t-2], [i1, p1] = zz[t-1], [i2, p2] = zz[t], last = d.length - 1, c = d[last].c, s = kind === "H" ? 1 : -1;
  if (Math.abs(p2 - p0) > .4*atr || i2 - i0 < 10 || last - i2 > 30) return null;
  const ext = s > 0 ? Math.max(p0, p2) : Math.min(p0, p2), height = s*(ext - p1), v = s*(p1 - c); if (!(v > 0 && v < height)) return null;
  return [[i0, p0, i2, p2], [i1, p1, last, p1]]; }
function cpFlag(d, atr){ const n = d.length, last = n - 1; if (n < 40) return null; const iq = cpArg(d, "h", n - 21, n - 5, true), a0 = Math.max(0, iq - 12);
  if (iq - a0 < 2) return null; const ip = cpArg(d, "l", a0, iq, false), pole = d[iq].h - d[ip].l; if (pole < 4*atr || iq - ip < 2) return null;
  let mh = -Infinity, ml = Infinity; const H = [], L = []; for (let j = iq + 1; j < n; j++){ mh = Math.max(mh, d[j].h); ml = Math.min(ml, d[j].l); H.push([j, d[j].h]); L.push([j, d[j].l]); }
  if (mh > d[iq].h + .2*atr || ml < d[iq].h - .5*pole || d[last].c < d[iq].h - .5*pole) return null;
  const [ku, bu] = cpFit(H), [kl, bl] = cpFit(L); if ((ku + kl)/2 > .05*atr) return null;
  const g0 = (ku - kl)*(iq + 1) + bu - bl, g1 = (ku - kl)*last + bu - bl, kind = g0 > 0 && g1 < .6*g0 ? "pennant" : "flag";
  return [kind, [[ip, d[ip].l, iq, d[iq].h], [iq + 1, ku*(iq + 1) + bu, last, ku*last + bu], [iq + 1, kl*(iq + 1) + bl, last, kl*last + bl]]]; }
function cpCup(d, atr){ const n = d.length, last = n - 1, c = d[last].c, w0 = Math.max(0, n - 120), ib = cpArg(d, "l", w0, n, false);
  if (ib - 10 < 0 || ib + 10 > last) return null; const il = cpArg(d, "h", Math.max(0, ib - 80), ib, true), ir = cpArg(d, "h", ib + 1, n, true);
  if (ib - il < 10 || ir - ib < 10) return null; const depth = Math.min(d[il].h, d[ir].h) - d[ib].l, rt = (ir - ib)/(ib - il);
  if (depth < 4*atr || Math.abs(d[il].h - d[ir].h) > .15*depth || rt < .5 || rt > 2) return null;
  let cnt = 0; for (let j = il; j <= ir; j++) if (d[j].l <= d[ib].l + depth/3) cnt++; if (cnt < .25*(ir - il)) return null;
  const lines = [[il, d[il].h, ir, d[ir].h], [il, d[il].h, ib, d[ib].l], [ib, d[ib].l, ir, d[ir].h]], m = last - ir;
  if (m <= 2) return ["round_bottom", lines];
  let ml = Infinity; for (let j = ir + 1; j < n; j++) ml = Math.min(ml, d[j].l);
  if (m >= 3 && m <= 20 && ml >= d[ir].h - .5*depth && c <= d[ir].h + .5*atr) return ["cup_handle", lines.concat([[ir, d[ir].h, last, c]])];
  return null; }
function cpDiamond(d, atr, a){ const zz = cpZigzag(d, a), seq = zz.length && zz[zz.length-1][2] === "L" ? zz.slice(-6) : zz.slice(-7, -1);   // = patterns._diamond
  if (seq.length < 6 || seq.map(q => q[2]).join("") !== "HLHLHL") return null;
  const [[ia, h0], [ib, l0], [ie, h1], [jf, l1], [ig, h2], [ik, l2]] = seq, last = d.length - 1, c = d[last].c;
  if (!(h1 - Math.max(h0, h2) >= .5*atr && Math.min(l0, l2) - l1 >= .5*atr && last - ik <= 25 && l1 - (h1 - l1) < c && c < l2)) return null;
  return [[ia, h0, ie, h1], [ie, h1, ig, h2], [ib, l0, jf, l1], [jf, l1, ik, l2]]; }
function cpIsland(d){ const n = d.length, look = 5, width = 10;   // = patterns._island
  for (let b = n - 1; b > Math.max(n - 1 - look, width); b--) for (let a = b - 1; a > Math.max(b - 1 - width, 0); a--){
    let mn = Infinity, mx = -Infinity; for (let x = a; x < b; x++){ mn = Math.min(mn, d[x].l); mx = Math.max(mx, d[x].h); }
    if (d[b].h < mn && d[a].l > d[a-1].h) return [[a, mx, b - 1, mx], [a, mn, b - 1, mn]]; }
  return null; }
function cpBump(d, atr){ const n = d.length, last = n - 1, lead = 30;   // = patterns._bump (lead-in line, bump >= 2x lead-in height and 3 ATR, close back under the line <= 10 bars ago)
  for (let i0 = n - 60; i0 >= Math.max(0, n - 120); i0 -= 5){ const e = i0 + lead, pts = []; for (let i = i0; i < e; i++) pts.push([i, d[i].l]);
    let [k, b] = cpFit(pts); if (k <= 0) continue; let sh = -Infinity; for (let i = i0; i < e; i++) sh = Math.max(sh, k*i + b - d[i].l); b -= sh;
    const ln = i => k*i + b; let h1 = -Infinity; for (let i = i0; i < e; i++) h1 = Math.max(h1, d[i].h - ln(i));
    const ip = cpArg(d, "h", e, last, true), h2 = d[ip].h - ln(ip); if (h1 <= 0 || h2 < 2*h1 || h2 < 3*atr) continue;
    let js = e - 1; for (let j = ip - 1; j >= e; j--) if (d[j].h - ln(j) <= h1){ js = j; break; }
    if ((d[ip].h - d[js].h)/(ip - js) < 1.5*k || d[last].c >= ln(last)) continue;
    let j1 = ip + 1; while (j1 < n && !(d[j1].c < ln(j1))) j1++; if (last - j1 > 10) continue;
    return [[i0, ln(i0), last, ln(last)], [js, d[js].h, ip, d[ip].h], [ip, d[ip].h, last, d[last].c]]; }
  return null; }
function cpFind(d){   // -> {pattern id: [[i0, p0, i1, p1], ...]} in d's own bar indices (same as patterns.find)
  const n = d.length, out = {}; if (n < 60) return out; const a = cpAtr(d), atr = a[n-1] || 1e-12;
  const piv = cpFractal(d, 3).filter(q => q[0] >= n - CP_W), up = cpLine(d, piv, "H", atr), lo = cpLine(d, piv, "L", atr), last = n - 1, c = d[last].c;
  const seg = (L, i0) => [i0, L[0]*i0 + L[1], last, L[0]*last + L[1]], cls = k => { const mv = k*CP_W/atr; return Math.abs(mv) < CP_FLAT ? "flat" : mv > 0 ? "up" : "down"; };
  if (up && lo){ const i0 = Math.max(Math.min(up[2], lo[2]), n - CP_W);
    if (last - i0 >= 15){ const g0 = (up[0] - lo[0])*i0 + up[1] - lo[1], g1 = (up[0] - lo[0])*last + up[1] - lo[1], key = cls(up[0]) + "," + cls(lo[0]); let pid = null;
      if (g0 > 0 && g1 > 0){ const r = g1/g0;
        if (r >= .7 && r <= 1.3) pid = {"up,up":"cp_channel_up", "down,down":"cp_channel_dn", "flat,flat":"cp_channel_h"}[key] || null;
        else if (r > 1.3) pid = key === "up,down" ? "cp_broadening" : null;
        else if (r < .75) pid = {"up,up":"cp_wedge_up", "down,down":"cp_wedge_dn", "flat,up":"cp_tri_asc", "down,flat":"cp_tri_desc", "down,up":"cp_tri_sym"}[key] || null; }
      if (pid) out[pid] = [seg(up, i0), seg(lo, i0)]; } }
  if (lo && piv.filter(q => q[2] === "L" && q[0] >= lo[2]).length >= 2){ const v = c - (lo[0]*last + lo[1]); if (v >= 0 && v <= CP_TOL*atr) out.cp_tl_support = [seg(lo, lo[2])]; }
  if (up && piv.filter(q => q[2] === "H" && q[0] >= up[2]).length >= 2){ const v = (up[0]*last + up[1]) - c; if (v >= 0 && v <= CP_TOL*atr) out.cp_tl_resist = [seg(up, up[2])]; }
  const zzw = cpZigzag(d, a).filter(z => z[0] >= n - CP_W);
  for (const [kind, pid] of [["H", "cp_multi_top"], ["L", "cp_multi_bottom"]]){ const ps = zzw.filter(z => z[2] === kind);
    if (ps.length >= 3){ const ref = ps[ps.length-1][1], same = ps.filter(z => Math.abs(z[1] - ref) <= .4*atr);
      if (same.length >= 3 && same[same.length-1][0] - same[0][0] >= 20 && (kind === "H" ? c < ref - .3*atr : c > ref + .3*atr)){ const lvl = same.reduce((t, z) => t + z[1], 0)/same.length; out[pid] = [[same[0][0], lvl, last, lvl]]; } } }
  const zf = cpZigzag(d, a), inv = d.map(b => ({h:-b.l, l:-b.h, c:-b.c}));
  for (const [kind, pid, multi] of [["H", "cp_dbl_top", "cp_multi_top"], ["L", "cp_dbl_bottom", "cp_multi_bottom"]]){ const d2 = out[multi] ? null : cpDouble(d, zf, atr, kind); if (d2) out[pid] = d2; }
  const fl = cpFlag(d, atr); if (fl) out["cp_" + fl[0] + "_bull"] = fl[1];
  const fb = cpFlag(inv, atr); if (fb) out["cp_" + fb[0] + "_bear"] = fb[1].map(([x, p, y, q]) => [x, -p, y, -q]);
  const cu = cpCup(d, atr); if (cu) out["cp_" + cu[0]] = cu[1];
  const dm = cpDiamond(d, atr, a); if (dm) out.cp_diamond_top = dm;
  const dmb = cpDiamond(inv, atr, a); if (dmb) out.cp_diamond_bottom = dmb.map(([x, p, y, q]) => [x, -p, y, -q]);
  const il = cpIsland(d); if (il) out.cp_island_top = il;
  const ilb = cpIsland(inv); if (ilb) out.cp_island_bottom = ilb.map(([x, p, y, q]) => [x, -p, y, -q]);
  const bp = cpBump(d, atr); if (bp) out.cp_bump_top = bp;
  const bpb = cpBump(inv, atr); if (bpb) out.cp_bump_bottom = bpb.map(([x, p, y, q]) => [x, -p, y, -q]);
  const hs = cpHs(d, atr, a); if (hs) out.cp_hs = hs;
  const ih = cpHs(inv, atr, a); if (ih) out.cp_ihs = ih.map(([x, p, y, q]) => [x, -p, y, -q]);
  return out; }
/* Candlestick patterns: port of modules/candles.py (keep in sync; tests/test_candles_js_parity.py). Textbook shapes, own thresholds; bias is the textbook one, not a tested edge. */
const CDL = {doji:["Doji","دوجي",null,"Dj"], doji_dragonfly:["Dragonfly doji","دوجي اليعسوب","buy","DjD"], doji_gravestone:["Gravestone doji","دوجي شاهد القبر","sell","DjG"],
  spinning_top:["Spinning top","سبينينج توب",null,"ST"], hammer:["Hammer","مطرقة","buy","Hm"], hanging_man:["Hanging man","الرجل المشنوق","sell","HM"],
  inv_hammer:["Inverted hammer","مطرقة مقلوبة","buy","IH"], shooting_star:["Shooting star","الشهاب","sell","SS"], marubozu_bull:["Bullish marubozu","ماروبوزو صاعد","buy","Mb+"],
  marubozu_bear:["Bearish marubozu","ماروبوزو هابط","sell","Mb-"], engulf_bull:["Bullish engulfing","ابتلاع شرائي","buy","En+"], engulf_bear:["Bearish engulfing","ابتلاع بيعي","sell","En-"],
  harami_bull:["Bullish harami","هارامي صاعد","buy","Hr+"], harami_bear:["Bearish harami","هارامي هابط","sell","Hr-"], piercing:["Piercing line","خط الاختراق","buy","Pc"],
  dark_cloud:["Dark cloud cover","السحابة السوداء","sell","DC"], morning_star:["Morning star","نجمة الصباح","buy","MS"], evening_star:["Evening star","نجمة المساء","sell","ES"],
  three_soldiers:["Three white soldiers","الجنود الثلاثة البيض","buy","3W"], three_crows:["Three black crows","الغربان الثلاثة السود","sell","3B"],
  tweezer_bottom:["Tweezer bottom","قاع الملقاط","buy","Tz+"], tweezer_top:["Tweezer top","قمة الملقاط","sell","Tz-"], inside_bar:["Inside bar","شمعة داخلية",null,"IB"], outside_bar:["Outside bar","شمعة خارجية",null,"OB"],
  three_inside_up:["Three inside up","الثلاثة الداخلية الصاعدة","buy","3I+"], three_inside_down:["Three inside down","الثلاثة الداخلية الهابطة","sell","3I-"],
  three_outside_up:["Three outside up","الثلاثة الخارجية الصاعدة","buy","3O+"], three_outside_down:["Three outside down","الثلاثة الخارجية الهابطة","sell","3O-"],
  abandoned_baby_bull:["Bullish abandoned baby","الطفل المهجور الصاعد","buy","AB+"], abandoned_baby_bear:["Bearish abandoned baby","الطفل المهجور الهابط","sell","AB-"],
  kicker_bull:["Bullish kicker","الركلة الصاعدة","buy","K+"], kicker_bear:["Bearish kicker","الركلة الهابطة","sell","K-"],
  belt_hold_bull:["Bullish belt hold","الحزام الصاعد","buy","BH+"], belt_hold_bear:["Bearish belt hold","الحزام الهابط","sell","BH-"],
  tasuki_up:["Upside tasuki gap","فجوة تاسوكي الصاعدة","buy","Tk+"], tasuki_down:["Downside tasuki gap","فجوة تاسوكي الهابطة","sell","Tk-"],
  rising_three:["Rising three methods","الطرق الثلاثة الصاعدة","buy","R3"], falling_three:["Falling three methods","الطرق الثلاثة الهابطة","sell","F3"],
  on_neck:["On-neck line","خط على الرقبة","sell","ON"], in_neck:["In-neck line","خط في الرقبة","sell","IN"]};
function cdlAt(d, i){ if (i < 10) return [];
  const body = k => Math.abs(d[k].c - d[k].o), rng = k => d[k].h - d[k].l, upW = k => d[k].h - Math.max(d[k].o, d[k].c), loW = k => Math.min(d[k].o, d[k].c) - d[k].l, bull = k => d[k].c > d[k].o, bear = k => d[k].c < d[k].o;
  let ab = 0, ar = 0; for (let k = i - 10; k < i; k++){ ab += body(k); ar += rng(k); } ab /= 10; ar /= 10;
  const tr = d[i-1].c - d[i-6].c, b = body(i), r = rng(i), u = upW(i), w = loW(i), out = []; if (r <= 0) return out;
  if (b <= .1*r){ if (u <= .1*r && w >= .6*r) out.push("doji_dragonfly"); else if (w <= .1*r && u >= .6*r) out.push("doji_gravestone"); else out.push("doji"); }
  else { if (w >= 2*b && u <= .5*b){ if (tr < 0) out.push("hammer"); else if (tr > 0) out.push("hanging_man"); }
    else if (u >= 2*b && w <= .5*b){ if (tr < 0) out.push("inv_hammer"); else if (tr > 0) out.push("shooting_star"); }
    else if (b <= .3*r && u >= b && w >= b) out.push("spinning_top");
    if (b >= .95*r && b >= ab) out.push(bull(i) ? "marubozu_bull" : "marubozu_bear"); }
  const j = i - 1, bj = body(j), o = d[i].o, c = d[i].c, oj = d[j].o, cj = d[j].c;
  if (bear(j) && bull(i) && o <= cj && c >= oj && b > bj) out.push("engulf_bull"); else if (bull(j) && bear(i) && o >= cj && c <= oj && b > bj) out.push("engulf_bear");
  if (bear(j) && bj >= ab && bull(i) && Math.max(o, c) <= oj && Math.min(o, c) >= cj && b < .6*bj) out.push("harami_bull");
  else if (bull(j) && bj >= ab && bear(i) && Math.max(o, c) <= cj && Math.min(o, c) >= oj && b < .6*bj) out.push("harami_bear");
  if (bear(j) && bj >= ab && bull(i) && o <= cj && (oj + cj)/2 < c && c < oj) out.push("piercing");
  else if (bull(j) && bj >= ab && bear(i) && o >= cj && oj < c && c < (oj + cj)/2) out.push("dark_cloud");
  if (tr < 0 && bear(j) && bull(i) && Math.abs(d[i].l - d[j].l) <= .1*ar) out.push("tweezer_bottom");
  else if (tr > 0 && bull(j) && bear(i) && Math.abs(d[i].h - d[j].h) <= .1*ar) out.push("tweezer_top");
  if (d[i].h < d[j].h && d[i].l > d[j].l) out.push("inside_bar");
  else if (d[i].h > d[j].h && d[i].l < d[j].l && !out.includes("engulf_bull") && !out.includes("engulf_bear")) out.push("outside_bar");
  const k = i - 2, bk = body(k), ok = d[k].o, ck = d[k].c;
  if (bear(k) && bk >= ab && body(j) <= .3*bk && bull(i) && c > (ok + ck)/2) out.push("morning_star");
  else if (bull(k) && bk >= ab && body(j) <= .3*bk && bear(i) && c < (ok + ck)/2) out.push("evening_star");
  const tri = [k, j, i];
  if (tri.every(x => bull(x) && body(x) >= .6*ab && upW(x) <= .3*body(x)) && ck < cj && cj < c && ok <= oj && oj <= ck && oj <= o && o <= cj) out.push("three_soldiers");
  else if (tri.every(x => bear(x) && body(x) >= .6*ab && loW(x) <= .3*body(x)) && ck > cj && cj > c && ck <= oj && oj <= ok && cj <= o && o <= oj) out.push("three_crows");
  const h = x => d[x].h, l = x => d[x].l;
  if (bear(k) && bk >= ab && bull(j) && Math.max(oj, cj) <= ok && Math.min(oj, cj) >= ck && bj < .6*bk && bull(i) && c > ok) out.push("three_inside_up");
  else if (bull(k) && bk >= ab && bear(j) && Math.max(oj, cj) <= ck && Math.min(oj, cj) >= ok && bj < .6*bk && bear(i) && c < ok) out.push("three_inside_down");
  if (bear(k) && bull(j) && oj <= ck && cj >= ok && bj > bk && bull(i) && c > cj) out.push("three_outside_up");
  else if (bull(k) && bear(j) && oj >= ck && cj <= ok && bj > bk && bear(i) && c < cj) out.push("three_outside_down");
  const rj = rng(j);
  if (bear(k) && bk >= ab && rj > 0 && bj <= .1*rj && h(j) < l(k) && h(j) < l(i) && bull(i)) out.push("abandoned_baby_bull");
  else if (bull(k) && bk >= ab && rj > 0 && bj <= .1*rj && l(j) > h(k) && l(j) > h(i) && bear(i)) out.push("abandoned_baby_bear");
  if (bear(j) && bj >= ab && bull(i) && b >= ab && o > oj) out.push("kicker_bull");
  else if (bull(j) && bj >= ab && bear(i) && b >= ab && o < oj) out.push("kicker_bear");
  if (tr < 0 && bull(i) && b >= ab && w <= .05*r) out.push("belt_hold_bull");
  else if (tr > 0 && bear(i) && b >= ab && u <= .05*r) out.push("belt_hold_bear");
  if (bull(k) && bull(j) && l(j) > h(k) && bear(i) && oj < o && o < cj && h(k) < c && c < l(j)) out.push("tasuki_up");
  else if (bear(k) && bear(j) && h(j) < l(k) && bull(i) && cj < o && o < oj && h(j) < c && c < l(k)) out.push("tasuki_down");
  const m = i - 4, bm = body(m), mid = [i-3, i-2, i-1], inM = x => body(x) <= .5*bm && h(x) <= h(m) && l(x) >= l(m);
  if (bull(m) && bm >= ab && bull(i) && b >= ab && c > d[m].c && mid.every(inM)) out.push("rising_three");
  else if (bear(m) && bm >= ab && bear(i) && b >= ab && c < d[m].c && mid.every(inM)) out.push("falling_three");
  if (tr < 0 && bear(j) && bj >= ab && bull(i) && o < l(j) && Math.abs(c - l(j)) <= .05*ar) out.push("on_neck");
  else if (tr < 0 && bear(j) && bj >= ab && bull(i) && o < cj && cj <= c && c <= cj + .1*bj) out.push("in_neck");
  return out; }
function cdlScan(d, last){ const n = d.length, res = []; for (let i = Math.max(10, n - (last || 150)); i < n; i++){ const ids = cdlAt(d, i); if (ids.length) res.push([i, ids]); } return res; }
/* Volume profile: rows [{h,l,v}] -> POC / value area (70%) / bins. Volume of each candle is spread across the price bins it touched. */
function vpCalc(rows, nb){
  nb = nb || 60; if (!rows.length) return null; const hasD = rows.some(r => r.d != null);
  let lo = Infinity, hi = -Infinity; rows.forEach(r => { if (r.l < lo) lo = r.l; if (r.h > hi) hi = r.h; });
  if (!(hi > lo)) return null; const st = (hi-lo)/nb, bins = new Array(nb).fill(0), dl = new Array(nb).fill(0);
  rows.forEach(r => { const a = Math.min(nb-1, Math.max(0, Math.floor((r.l-lo)/st))), b = Math.min(nb-1, Math.max(0, Math.floor((r.h-lo)/st))), v = (r.v || 0) / (b-a+1), dd = (r.d || 0) / (b-a+1); for (let i = a; i <= b; i++){ bins[i] += v; dl[i] += dd; } });
  let pi = 0; bins.forEach((v,i) => { if (v > bins[pi]) pi = i; });
  const tot = bins.reduce((a,b) => a+b, 0); let acc = bins[pi], a = pi, b = pi;
  while (acc < tot*0.7 && (a > 0 || b < nb-1)){ const up = b < nb-1 ? bins[b+1] : -1, dn = a > 0 ? bins[a-1] : -1; if (up >= dn){ b++; acc += bins[b]; } else { a--; acc += bins[a]; } }
  const mid = i => lo + (i+.5)*st;
  return {poc:mid(pi), vah:lo+(b+1)*st, val:lo+a*st, lo, hi, st, bins, dl, hasD, max:bins[pi]};
}
// volume profile v2: rows {l,h,v,d,tp} spread as a triangle peaked at the typical price (H+L+C)/3 (closer to where trading happened than an even
// spread), or rows {pts:[[price, vol, delta]...]} = real trades by price (live footprint) scaled to the candle volume
function vpCalc2(rows, nb){
  if (!rows.length) return null; let lo = Infinity, hi = -Infinity; rows.forEach(r => { if (r.l < lo) lo = r.l; if (r.h > hi) hi = r.h; });
  if (!(hi > lo)) return null; const st = (hi-lo)/nb, bins = new Float64Array(nb), dl = new Float64Array(nb), at = p => Math.min(nb-1, Math.max(0, Math.floor((p-lo)/st)));
  rows.forEach(r => { if (r.pts){ r.pts.forEach(([p, v, d]) => { const i = at(p); bins[i] += v; dl[i] += d; }); return; }
    const a = at(r.l), b = at(r.h), span = Math.max(1e-12, r.h - r.l); let ws = 0; const w = [];
    for (let i = a; i <= b; i++){ const m = lo + (i+.5)*st, x = 1 - Math.abs(m - r.tp)/span; w.push(Math.max(.25, x)); ws += w[w.length-1]; }
    for (let i = a; i <= b; i++){ const f = w[i-a]/ws; bins[i] += (r.v || 0)*f; dl[i] += (r.d || 0)*f; } });
  let pi = 0; for (let i = 1; i < nb; i++) if (bins[i] > bins[pi]) pi = i;
  let tot = 0; for (let i = 0; i < nb; i++) tot += bins[i]; let acc = bins[pi], a = pi, b = pi;
  while (acc < tot*0.7 && (a > 0 || b < nb-1)){ const up = b < nb-1 ? bins[b+1] : -1, dn = a > 0 ? bins[a-1] : -1; if (up >= dn){ b++; acc += bins[b]; } else { a--; acc += bins[a]; } }
  return {poc:lo + (pi+.5)*st, vah:lo+(b+1)*st, val:lo+a*st, lo, hi, st, bins:[...bins], dl:[...dl], max:bins[pi], pi};
}
/* per-indicator notes: what it is and how to read it (shown with the ⓘ button in the Indicators menu) */
const IND_HELP = {
  ma:["Moving averages (SMA / EMA / WMA, up to 7 lines). Fast lines (9-21) follow price; slow ones (50-200) show the swing trend. Price above a line = bullish bias, below = bearish; a fast line crossing a slow one = momentum shift. EMA reacts fastest, SMA is smoothest, WMA weights recent bars more.","المتوسطات المتحركة (SMA / EMA / WMA، لحد 7 خطوط). الفترات القصيرة (9-21) بتتبع السعر؛ الطويلة (50-200) اتجاه السوينج. السعر فوق الخط = تحيز صاعد، تحته = هابط؛ تقاطع خط سريع مع بطيء = تحول زخم. EMA أسرع رد فعل، SMA أنعم، WMA بيوزن الشموع الأحدث أكتر."],
  vwap:["VWAP: average price weighted by volume. Above = buyers in control, below = sellers. Institutions use it as a fair-value line.","VWAP: متوسط السعر موزون بالحجم. فوقه = المشترين مسيطرين، تحته = البائعين. خط القيمة العادلة للمؤسسات."],
  sig:["SOURCE: the server scanner (main.py scan worker → scan_entry): the best-scoring plan for THIS symbol and THIS timeframe. A plan with no journal trade yet shows as an arrow + \"possible LONG/SHORT · ~N min\" (a rough time to reach the entry, not a forecast); a box only once the journal filled it. Scanner signal: BUY/SELL arrow on the signal candle with the plan (Entry blue, SL red, TP green). Past journal signals for this symbol also show as arrows (green ✓ hit TP, red ✗ hit SL). Drag the plan handle to resize the lines.","المصدر: سكانر السيرفر (main.py ← scan_entry): أعلى خطة سكور للرمز ده والفريم ده. الخطة اللي لسه مالهاش صفقة في الجورنال بتظهر سهم + \"possible LONG/SHORT · ~N min\" (وقت تقريبي للوصول للدخول، مش توقّع)؛ البوكس بيظهر بس لما الجورنال يدخلها. إشارة السكانر: سهم شراء/بيع على شمعة الإشارة مع الخطة (دخول أزرق، ستوب أحمر، أهداف خضرا). إشارات الجورنال السابقة للرمز بتظهر كأسهم (✓ ضرب الهدف، ✗ ضرب الستوب). اسحب مقبض الخطة لتغيير الطول."],
  flow:["Classic order-flow lines: a coloured level where heavy absorption or a sweep (liquidity grab) just happened. Price often reacts there again.","خطوط تدفق الأوامر: مستوى ملوّن فيه امتصاص قوي أو سحب سيولة. السعر غالباً بيتفاعل معاه تاني."],
  oob:["Descriptive only, NOT a trade signal: no entry, no size, no orders. The last opposite candle before an impulse (body >= 1.5 ATR that closes beyond the last 10 candles). Strength = average of the volume and displacement percentiles over the last 100 candles (a rank, not a probability). Mitigated = a later close came back into the zone. Same rules as modules/own_orderflow.py.","وصفي بس، مش إشارة تداول: مفيش دخول ولا حجم ولا أوامر. آخر شمعة عكسية قبل اندفاع (جسم >= 1.5 ATR وقفل برا آخر 10 شموع). القوة = متوسط ترتيب الفوليوم والاندفاع في آخر 100 شمعة (ترتيب مش احتمال). اتعالج = إغلاق لاحق رجع جوا المنطقة. نفس قواعد modules/own_orderflow.py."],
  olv:["Descriptive only, NOT a trade signal: no entry, no size, no orders. From the edges of the order blocks that are not mitigated and the POC of the own profile: the closest level at least 0.5 ATR above and below the last close, with its distance in ATR.","وصفي بس، مش إشارة تداول: مفيش دخول ولا حجم ولا أوامر. من أطراف الأوردر بلوكس اللي متعالجتش والـ POC بتاع البروفايل الخاص: أقرب مستوى على بعد 0.5 ATR على الأقل فوق وتحت آخر إغلاق، ومسافته بالـ ATR."],
  ovp:["Descriptive only, NOT a trade signal: no entry, no size, no orders. Executed volume and delta per price bin (bin = ATR / 10) from the prints this chart received live; POC = the busiest bin; big = 3x the median bin. Empty until live prints arrive.","وصفي بس، مش إشارة تداول: مفيش دخول ولا حجم ولا أوامر. الفوليوم المنفذ والدلتا لكل مستوى سعر (المستوى = ATR / 10) من الصفقات اللي الشارت استلمها لايف؛ POC = أكتر مستوى؛ كبير = 3 أضعاف الوسيط. فاضي لحد ما توصل صفقات لايف."],
  oab:["Descriptive only, NOT a trade signal: no entry, no size, no orders. 60-second windows with 4+ prints, a range <= 0.05 % and one price level >= 3x the median level. The % is that level's share of the window volume, not a win rate; the colour is only a candidate reading (grey = unclear).","وصفي بس، مش إشارة تداول: مفيش دخول ولا حجم ولا أوامر. نوافذ 60 ثانية فيها 4 صفقات أو أكتر، مدى <= 0.05 % ومستوى سعر واحد >= 3 أضعاف الوسيط. النسبة = حصة المستوى من فوليوم النافذة مش نسبة نجاح؛ اللون قراءة محتملة بس (رمادي = مش واضح)."],
  stratb:["Strategy setup boxes: each lab strategy's past setups on this chart, box = target zone, faint red = stop, label = result in R. Off by default; history, not a signal.","صناديق صفقات الاستراتيجيات: صفقات كل استراتيجية من المعمل على الشارت، الصندوق = الهدف، الأحمر الخفيف = الستوب، والرقم = النتيجة بالـ R. مقفولة افتراضياً؛ دي تاريخ مش إشارة."],
  bpr:["BPR (Balanced Price Range, ICT): a fair value gap, then within 20 candles a gap of the OTHER side that overlaps it - the overlap is the BPR. Its side is the newer gap's (bearish gap then bullish gap = support ▲; the mirror = resistance ▼). Known at the close of the second gap (it never repaints). Waiting = untouched; tested = price came back into it (that touch is the trade); broken = a close beyond the far edge. Plan on the newest tested zone: entry at the near edge, stop past the far edge (+0.25 ATR), TP1 = 2R, TP2 = the high / low reached after it formed (or 3R). Every new BPR goes to the Strategy Ledger as its own strategy.","BPR (منطقة سعر متوازنة، ICT): فجوة FVG وبعدها خلال 20 شمعة فجوة من الاتجاه العكسي متقاطعة معاها - المنطقة المشتركة هي الـ BPR. اتجاهها هو اتجاه الفجوة الأحدث (فجوة هابطة بعدها صاعدة = دعم ▲؛ والعكس = مقاومة ▼). بتتأكد مع قفلة شمعة الفجوة التانية (مابتعيدش رسم نفسها). مستني = ماتلمستش؛ اتلمس = السعر رجعلها (اللمسة دي هي الصفقة)؛ اتكسر = قفلة ورا الطرف التاني. الخطة على آخر منطقة اتلمست: دخول عند الطرف القريب، ستوب ورا الطرف التاني (+0.25 ATR)، TP1 = 2R، TP2 = أعلى / أقل سعر بعد التكوين (أو 3R). كل BPR جديد بيتسجل في دفتر الاستراتيجيات كاستراتيجية لوحدها."],
  mk:["Scanner plan badge: the SAME plan as Signals (SIG) - server scanner, this symbol + timeframe - written as ▼ SELL / ▲ BUY at the entry, with TP1-3 dots and SL at the right edge. It is NOT computed from order flow (the old name said so by mistake).","شارة خطة السكانر: نفس خطة الإشارات (SIG) - سكانر السيرفر للرمز والفريم ده - مكتوبة ▼ SELL / ▲ BUY عند الدخول مع نقط TP1-3 والـ SL على الطرف اليمين. مش محسوبة من الأوردر فلو (الاسم القديم كان غلط)."],
  volume:["Volume bars under price, coloured by real delta (buy minus sell) when trades are flowing. Big green = aggressive buying, big red = aggressive selling; a big bar with a tiny candle = absorption.","أعمدة الفوليوم ملوّنة بالدلتا الحقيقية (شراء − بيع). أخضر كبير = شراء عدواني، أحمر كبير = بيع عدواني؛ عمود كبير مع شمعة صغيرة = امتصاص."],
  rsi:["RSI: momentum 0–100. Above 70 = overbought, below 30 = oversold. Divergence (price makes a new high, RSI doesn't) warns of reversal.","RSI: الزخم من 0 لـ100. فوق 70 تشبع شرائي، تحت 30 تشبع بيعي. الدايفرجنس (سعر قمة جديدة وRSI لأ) تحذير انعكاس."],
  macd:["MACD: trend momentum. Line crossing above the signal line = bullish; histogram growing = momentum building. Best used with the trend, not against it.","MACD: زخم الاتجاه. تقاطع الخط فوق السيجنال = صاعد؛ الهيستوجرام بيكبر = الزخم بيزيد. الأفضل مع الاتجاه مش ضده."],
  vp:["Volume Profile (right side): volume per price row. POC = most traded price (magnet), VAH/VAL = 70% value area. Each row splits green (buy) / red (sell) with its delta; thin rows between thick ones are gaps — price tends to move fast through them.","بروفايل الحجم (يمين): الحجم لكل مستوى سعر. POC أكتر سعر اتداول (مغناطيس)، VAH/VAL منطقة القيمة 70%. كل صف أخضر (شراء)/أحمر (بيع) مع الدلتا؛ الصفوف الرفيعة بين سميكة = فجوات والسعر بيعدي فيها بسرعة."],
  bvd:["Breakout Volume Delta: when price closes through a swing high/low it labels who was stronger inside the breakout bar (▲ BUY n% / ▼ SELL n% / ⚠ weak). '~' means estimated from the candle, no live trades yet.","Breakout Volume Delta: لما السعر يكسر قمة/قاع بيكتب مين كان الأقوى جوه شمعة الكسر. '~' = تقدير من الشمعة."],
  ew:["Elliott waves (auto): the last confirmed swing pivots are numbered 1-2-3-4-5 when they obey the impulse rules (wave 2 never beyond the start, wave 3 never the shortest, wave 4 never overlaps wave 1) and A-B-C after it. Wave 3 is usually the strongest; after 5 expect a correction. Labels carry the timeframe — a count on 5m is a small wave inside the 1H one.","موجات إليوت (تلقائي): آخر قمم وقيعان مؤكدة بتتسمّى 1-2-3-4-5 لو بتحترم قواعد الموجة الدافعة (الموجة 2 ما تتخطاش البداية، الموجة 3 مش الأقصر، الموجة 4 ما تلمسش منطقة الموجة 1) وبعدها A-B-C. الموجة 3 غالباً الأقوى؛ بعد 5 توقع تصحيح. الرقم بيتكتب مع التايم فريم."],
  harm:["Harmonic patterns (Gartley/Bat/Butterfly/Crab/Cypher): X-A-B-C-D legs with Fibonacci ratios. The D point is the potential reversal zone; confirm with a candle before entering.","الهارمونيك: أرجل X-A-B-C-D بنسب فيبوناتشي. نقطة D منطقة انعكاس محتملة؛ أكّد بشمعة قبل الدخول."],
  kz:["Kill zones: Asia/London/New York session boxes. Highs/lows of finished sessions are liquidity that price often raids. Most reliable setups appear in London and NY.","كيل زون: صناديق آسيا/لندن/نيويورك. قمم وقيعان الجلسات المنتهية سيولة السعر بيسحبها. أقوى السيناريوهات في لندن ونيويورك."],
  fp:["HISTORY: real per-price data exists only for candles this browser recorded or fetched (OKX returns 100 prints per call, so a busy market reaches back a few candles). The always-on recorder (recorder/, FOOTPRINT_SERVER_URL) gives 7 days. Footprint: sell × buy volume at each price inside each candle. Imbalances (one side far bigger) show who is pushing; big numbers at the extremes = absorption.","التاريخ: البيانات الحقيقية لكل سعر موجودة بس للشموع اللي المتصفح ده سجّلها أو جابها (OKX بيدي 100 صفقة في الطلب، فالسوق السريع بيرجع كام شمعة بس). المسجّل الدائم (recorder/، FOOTPRINT_SERVER_URL) بيدي 7 أيام. فوتبرنت: حجم البيع × الشراء لكل سعر جوه الشمعة. عدم التوازن بيوضح مين بيدفع؛ أرقام كبيرة عند الأطراف = امتصاص."],
  cvd:["CVD = running sum of (buy - sell) volume from the first visible candle. SOLID blue line + coloured bars = REAL delta (the candle has footprint trades); DOTTED grey + grey bars = ESTIMATE from candle shape (close position inside the range x volume) - a guess, not order flow. Use it for direction and divergence against price, and trust only the solid part.","CVD = مجموع (شراء - بيع) التراكمي من أول شمعة ظاهرة. الخط الأزرق المتصل + الأعمدة الملونة = دلتا حقيقية (الشمعة فيها صفقات فوت برينت)؛ المنقّط الرمادي + الأعمدة الرمادي = تقدير من شكل الشمعة (مكان الإغلاق في المدى × الفوليوم) - تخمين مش أوردر فلو. استخدمه للاتجاه والدايفرجنس مع السعر، واعتمد على الجزء المتصل بس."],
  delta:["Delta per candle: buy volume minus sell volume. Positive = buyers aggressive. Price rising on falling delta = weak move.","دلتا كل شمعة: شراء − بيع. موجبة = مشترين عدوانيين. سعر طالع ودلتا نازلة = حركة ضعيفة."],
  bub:["Bubbles: big prints (smart/whale) sized by volume, green buy / red sell. Clusters at a level = real interest there.","فقاعات: صفقات كبيرة (سمارت/حوت) بحجم الحجم، أخضر شراء/أحمر بيع. تجمّع عند مستوى = اهتمام حقيقي."],
  dot:["Dots: ◆ sweep (liquidity grabbed) and ⊗ absorption (heavy volume, price barely moves). Number ×n = repeats collapsed into one.","نقط: ◆ سحب سيولة و⊗ امتصاص. ×n = تكرارات اتجمعت في علامة واحدة."],
  dom:["Depth heat-map: resting limit orders (bid/ask) over time. Bright bands = big walls; vanishing walls = spoofing or filled orders.","خريطة العمق: الأوامر المعلقة بمرور الوقت. أشرطة ساطعة = جدران كبيرة؛ اختفاؤها = سحب أو تنفيذ."],
  adx:["ADX / DMI (Wilder, 14): ADX (gold) measures trend STRENGTH, not direction: above 25 = trending, below 20 = range. +DI (green) above -DI (red) = buyers lead, below = sellers lead. A rising ADX with +DI on top = strong up-trend.","ADX / DMI (وايلدر 14): الـ ADX (دهبي) بيقيس قوة الترند مش اتجاهه: فوق 25 = فيه ترند، تحت 20 = رينج. +DI (أخضر) فوق -DI (أحمر) = المشترين ماسكين، تحته = البايعين. ADX طالع و+DI فوق = ترند صاعد قوي."],
  cci:["CCI (20): how far the typical price is from its average, in units of mean deviation. Above +100 = unusually strong (momentum or overbought), below -100 = unusually weak. Crossing back inside ±100 often marks the end of the push.","CCI (20): السعر بعيد قد إيه عن متوسطه. فوق +100 = قوة غير عادية (زخم أو تشبع شراء)، تحت -100 = ضعف غير عادي. الرجوع جوه ±100 غالباً نهاية الموجة."],
  psar:["Parabolic SAR (0.02 / 0.2): dots under the candles = up-trend (green), above = down-trend (red). When price touches the dots they flip sides - a trailing-stop and trend-flip tool. Weak in sideways markets.","Parabolic SAR (0.02 / 0.2): نقط تحت الشموع = ترند صاعد (أخضر)، فوق = هابط (أحمر). لما السعر يلمس النقط بتقلب الناحية التانية - أداة وقف متحرك وتغيّر ترند. ضعيف في السوق العرضي."],
  dot3:["Depth of Trade: one switch for bubbles + depth heat-map + dots + BUY/SELL markers. ⚙ opens colours and sizes.","Depth of Trade: مفتاح واحد للفقاعات + خريطة العمق + النقط + علامات الشراء/البيع. ⚙ للألوان والأحجام."],
};
/* Chart modes = indicator bundles (ids of the Indicators menu). Everything not listed is switched off, except display options. */
const CHART_MODES = [
  {id:"clean", en:"Clean", ar:"نظيف", on:["ma","volume","sig"], ma:[9,21], tipEn:"Candles, EMA 9/21, volume and scanner signals only.", tipAr:"شموع + EMA 9/21 + فوليوم + إشارات السكانر بس."},
  {id:"kzs", en:"Kill Zone Sniper", ar:"قناص الكيل زون", on:["ma","kz","kzs","volume","sig"], ma:[9,21], tipEn:"Sessions + kill zones, the Kill Zone Sniper overlay, EMA 9/21 (the REJ filter), volume, signals. Intraday (1H and lower).", tipAr:"الجلسات + الكيل زون + قناص الكيل زون + EMA 9/21 + فوليوم + إشارات. للانترادي (ساعة وأقل)."},
  {id:"smc", en:"ICT / SMC", ar:"ICT / SMC", on:["ma","kz","lv","ll","smt","sig","volume"], ma:[9,21], tipEn:"Liquidity view: sessions, open levels, XPIX MTF liquidity levels, SMT, signals.", tipAr:"عرض السيولة: الجلسات، مستويات الفتح، مستويات XPIX، SMT، الإشارات."},
  {id:"flow", en:"Order flow", ar:"أوردر فلو", on:["vwap","dcol","bub","dot","dom","mk","delta","vp","volume","sig"], tipEn:"Order-flow column, bubbles, dots, depth, delta, volume profile, VWAP.", tipAr:"عمود الأوردر فلو، الفقاعات، النقط، العمق، الدلتا، بروفايل الفوليوم، VWAP."},
  {id:"swing", en:"Swing", ar:"سوينج", on:["ma","don","lv","ll","rsi","adx","sig","volume"], ma:[21,50], tipEn:"EMA 21/50, Donchian ensemble, open levels, XPIX levels, RSI, ADX (trend strength). Best on 4H / 1D.", tipAr:"EMA 21/50، Donchian، مستويات الفتح، مستويات XPIX، RSI، ADX (قوة الترند). أحسن على 4 ساعات / يومي."},
  {id:"mt5", en:"MT5", ar:"MT5", on:["mt5","r2","volume","sig"], tipEn:"The MT5 phone layout: MA ribbon + SAR + fractals and the RSI(2) + OsMA window.", tipAr:"شكل شارت MT5: ريبون المتوسطات + SAR + فراكتال ونافذة RSI(2) + OsMA."},
];
const indHelp = id => { const v = IND_HELP[id]; return v ? v[lang === "ar" ? 1 : 0] : ""; };
const VP_TFS = [["5m","5m"],["15m","15m"],["1H","1H"],["4H","4H"],["1D","1D"]];
const FIB_PRESETS = {
  "Retracement":[0,0.236,0.382,0.5,0.618,0.786,1],
  "Fibo POP":[0,0.5,0.559,0.669,0.786,1],
  "Fib Monkey Strategy":[-0.99,-0.66,-0.33,0.03,0.63,0.78,0.99],
  "Fib Target Prices":[0,0.5,1,-1,-2,-2.5,-3,-4],
  "SNR (Support & Resistance)":[2.64,2.6,2.56,2.47,1.55,1,0,-0.21,-0.255,-0.29],
  "CRT (Candle Range Theory)":[2.64,2.6,2.56,1.55,1.47,1,0,-0.21,-0.255,-0.29,-0.4],
  "OTE (Optimal Trade Entry)":[0,0.5,0.62,0.705,0.79,1],
  "Zone Gold & Silver":[0,0.232,0.25,0.688,0.718,0.786,0.804,0.822,1],
  "Premium / Discount":[0,0.5,1],
  "Fib retracement (earn every day)":[2.64,2.6,2.56,1.55,1.47,1,0,-0.21,-0.255,-0.3,-0.39]
};
const TFS = [["5s","5s"],["15s","15s"],["30s","30s"],["1m","1m"],["5m","5m"],["13m","13m"],["15m","15m"],["30m","30m"],["1H","1h"],["2H","2h"],["3H","3h"],["4H","4h"],["6H","6h"],["7H","7h"],["8H","8h"],["12H","12h"],["1D","1d"],["3D","3d"],["1W","1w"],["1M","1M"]];

