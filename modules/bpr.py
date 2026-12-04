"""BPR - Balanced Price Range (ICT) as a full method, owner 2026-12-04: "all its rules, its dimensions, its school, ready trades with
timeframe alignment". Doc: docs/BPR.md. The chart port is modules/ws/21g_bpr.js (tests/test_bpr_js_parity.py keeps them identical).

1) Zones (two kinds)
   * FVG (same rule as modules/signals.fvgs_bull): bullish at bar i when low[i] > high[i-2] -> zone (high[i-2], low[i]);
     bearish when high[i] < low[i-2] -> zone (high[i], low[i-2]). Gaps smaller than MIN_FVG_ATR x ATR are ignored.
   * IFVG (inverted FVG): an FVG whose far edge is CLOSED through within INV_BARS bars flips its role at that close
     (bullish gap closed below -> acts bearish). Known at the inverting close.
   * kind "fvg": an FVG, then within MAX_GAP bars an FVG of the OTHER side overlapping it -> the overlap is the BPR.
     kind "ifvg": the same with two IFVGs facing each other (owner: "two inverse gaps facing each other").
     Side = the newer one's side (bearish then bullish = bullish BPR = support; the mirror = resistance). Overlaps thinner than
     MIN_OVERLAP_ATR x ATR are ignored. A BPR is known at the close of its newer leg (i2): it never repaints.
   * Life: first wick into the zone = the test = the trade (whatever that candle closes: no hindsight filter); a close beyond the far
     edge = broken.
2) Dimensions (all from bars <= i2, so a grade never uses the future)
   * sweep   : before the BPR price took liquidity on the other side (bullish: the lowest low of [i1-3, i2] is under the lowest low of
               the SWEEP_LB bars before that window) - the classic ICT precondition.                                    +2
   * disp    : displacement - the middle candle of the newer leg (i2-1) has a body >= DISP_ATR x ATR.                  +1
   * pd      : premium / discount - a bullish zone's middle is in the lower half of the last PD_LB bars' range (discount),
               a bearish one in the upper half (premium).                                                              +1
   * size    : zone height >= 0.3 ATR.                                                                                  +1
   * htf     : the higher timeframe's bias (close vs its EMA 50 and the EMA's slope over 5 bars) agrees +2 / disagrees -2.
   * htfzone : the zone's middle sits inside a not-broken FVG or BPR of the same side on the higher timeframe.          +2
   Grade: A+ >= 7, A >= 5, B >= 3, else C. Reasons are written in Arabic and English.
3) Plan (rule, not advice), fixed at formation: entry at the near edge ("edge") or the middle ("ce" = consequent encroachment),
   stop = far edge -/+ STOP_ATR x ATR(i2), TP1 = 2R, TP2 = the draw on liquidity = the extreme of the LIQ_LB bars before i2 on the
   trade's side if it lies beyond TP1, else 3R.
4) Timeframe chain (HTF_OF): 5m->1H, 15m->4H, 1H->4H, 4H->1D, 1D->1W. A READY trade = a zone that is still fresh, whose entry is within
   NEAR_ATR x ATR of the last close, graded with the higher timeframe's context.
Pure functions. Mock-tested only (the sandbox cannot reach exchanges)."""
from __future__ import annotations

MAX_GAP = 20
INV_BARS = 50
MIN_FVG_ATR = 0.10
MIN_OVERLAP_ATR = 0.05
STOP_ATR = 0.25
ATR_N = 14
SWEEP_LB = 20
DISP_ATR = 1.0
PD_LB = 50
LIQ_LB = 50
NEAR_ATR = 1.5
EMA_N = 50
HTF_OF = {"1m": "15m", "3m": "15m", "5m": "1h", "15m": "4h", "30m": "4h", "1h": "4h", "2h": "1d", "4h": "1d", "1d": "1w"}
GRADES = ((7, "A+"), (5, "A"), (3, "B"))


def atr_series(h, l, c, n: int = ATR_N) -> list:
    """Simple ATR: mean true range of the last n bars (None before n bars)."""
    tr, out = [], []
    for i in range(len(c)):
        tr.append(h[i] - l[i] if i == 0 else max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])))
        out.append(sum(tr[-n:]) / n if i + 1 >= n else None)
    return out


def fvgs(h, l, atr, min_atr: float = MIN_FVG_ATR) -> list:
    out = []
    for i in range(2, len(h)):
        a = atr[i] or 0.0
        if l[i] > h[i - 2] and l[i] - h[i - 2] >= min_atr * a:
            out.append({"i": i, "side": 1, "lo": float(h[i - 2]), "hi": float(l[i])})
        elif h[i] < l[i - 2] and l[i - 2] - h[i] >= min_atr * a:
            out.append({"i": i, "side": -1, "lo": float(h[i]), "hi": float(l[i - 2])})
    return out


def ifvgs(G: list, c) -> list:
    """Inverted gaps: the first close through the far edge within INV_BARS flips the role; i = that close's bar. Sorted by (i, src)."""
    out = []
    n = len(c)
    for g in G:
        for k in range(g["i"] + 1, min(n, g["i"] + 1 + INV_BARS)):
            if (c[k] < g["lo"]) if g["side"] > 0 else (c[k] > g["hi"]):
                out.append({"i": k, "side": -g["side"], "lo": g["lo"], "hi": g["hi"], "src": g["i"]})
                break
    out.sort(key=lambda x: (x["i"], x["src"]))
    return out


def find(o, h, l, c, max_gap: int = MAX_GAP, min_overlap_atr: float = MIN_OVERLAP_ATR, min_fvg_atr: float = MIN_FVG_ATR, kind: str = "fvg") -> list:
    """All BPRs of one kind. Each: {kind, i1, i2, side, lo, hi, state: fresh|tested|broken, t (test bar), b (broken bar), plan}."""
    n = len(c)
    atr = atr_series(h, l, c)
    G = fvgs(h, l, atr, min_fvg_atr)
    if kind == "ifvg":
        G = ifvgs(G, c)
    out, used = [], set()
    for j, g2 in enumerate(G):
        a = atr[g2["i"]] or 0.0
        for g1 in reversed(G[:j]):   # the nearest older leg of the other side that overlaps
            if g2["i"] - g1["i"] > max_gap:
                break
            key1 = (g1["i"], g1.get("src", -1))
            if g1["side"] == g2["side"] or key1 in used or g1["i"] == g2["i"]:
                continue
            lo, hi = max(g1["lo"], g2["lo"]), min(g1["hi"], g2["hi"])
            if hi - lo < max(min_overlap_atr * a, 1e-12):
                continue
            used.add(key1)
            z = {"kind": kind, "i1": g1["i"], "i2": g2["i"], "side": g2["side"], "lo": lo, "hi": hi, "state": "fresh", "t": None, "b": None, "plan": None}
            bull = z["side"] > 0
            for k in range(g2["i"] + 1, n):
                if z["t"] is None and ((l[k] <= hi) if bull else (h[k] >= lo)):   # first wick into the zone = the test = the trade
                    z["state"], z["t"] = "tested", k
                    z["plan"] = plan_at_formation(z, h, l, c, atr=atr)
                if (c[k] < lo) if bull else (c[k] > hi):   # a close beyond the far edge ends the zone
                    z["state"], z["b"] = "broken", k
                    break
            out.append(z)
            break
    return out


def plan_at_formation(z: dict, h, l, c, mode: str = "edge", atr=None) -> dict:
    """Entry at the near edge ("edge") or the middle ("ce"), stop beyond the far edge, TP1 2R, TP2 = the draw on liquidity known at i2
    (the extreme of the LIQ_LB bars before i2 on the trade's side) if beyond TP1, else 3R. Only bars <= i2 are used."""
    atr = atr or atr_series(h, l, c)
    i2 = z["i2"]
    a = atr[i2] or 0.0
    bull = z["side"] > 0
    mid = (z["lo"] + z["hi"]) / 2
    entry = mid if mode == "ce" else (z["hi"] if bull else z["lo"])
    stop = z["lo"] - STOP_ATR * a if bull else z["hi"] + STOP_ATR * a
    r = abs(entry - stop)
    tp1 = entry + 2 * r if bull else entry - 2 * r
    w = range(max(0, i2 - LIQ_LB), i2)
    liq = (max(h[k] for k in w) if bull else min(l[k] for k in w)) if len(w) else None
    tp2 = liq if liq is not None and ((liq > tp1) if bull else (liq < tp1)) else (entry + 3 * r if bull else entry - 3 * r)
    return {"entry": entry, "stop": stop, "tps": [tp1, tp2], "mode": mode}


def ema(c, n: int = EMA_N) -> list:
    out, e, k = [], None, 2 / (n + 1)
    for x in c:
        e = x if e is None else x * k + e * (1 - k)
        out.append(e)
    return out


def htf_context(o, h, l, c) -> dict:
    """The higher timeframe's bias (+1 / -1 / 0: close vs EMA 50 and the EMA's 5-bar slope) and its live zones (FVGs and BPRs not broken)."""
    n = len(c)
    if n < EMA_N + 6:
        return {"bias": 0, "zones": []}
    e = ema(c)
    bias = 1 if c[-1] > e[-1] and e[-1] > e[-6] else -1 if c[-1] < e[-1] and e[-1] < e[-6] else 0
    atr = atr_series(h, l, c)
    zones = []
    for g in fvgs(h, l, atr):   # an FVG counts while no close went beyond its far edge
        if not any(((c[k] < g["lo"]) if g["side"] > 0 else (c[k] > g["hi"])) for k in range(g["i"] + 1, n)):
            zones.append({"side": g["side"], "lo": g["lo"], "hi": g["hi"], "what": "fvg"})
    for z in find(o, h, l, c):
        if z["state"] != "broken":
            zones.append({"side": z["side"], "lo": z["lo"], "hi": z["hi"], "what": "bpr"})
    return {"bias": bias, "zones": zones}


def features(z: dict, o, h, l, c, atr=None, htf: dict | None = None) -> dict:
    """Points and reasons for one zone (bars <= i2 only; htf = htf_context of the higher timeframe or None)."""
    atr = atr or atr_series(h, l, c)
    i1, i2, bull = z["i1"], z["i2"], z["side"] > 0
    a = atr[i2] or 1e-12
    pts, why = 0, []
    w0 = max(0, i1 - 3)
    pre = range(max(0, w0 - SWEEP_LB), w0)
    if len(pre):
        if bull and min(l[w0:i2 + 1]) < min(l[k] for k in pre):
            pts += 2
            why.append(("swept sell-side liquidity first", "سحب سيولة تحت قاع سابق قبلها"))
        if not bull and max(h[w0:i2 + 1]) > max(h[k] for k in pre):
            pts += 2
            why.append(("swept buy-side liquidity first", "سحب سيولة فوق قمة سابقة قبلها"))
    if i2 >= 1 and abs(c[i2 - 1] - o[i2 - 1]) >= DISP_ATR * a:
        pts += 1
        why.append(("displacement candle", "شمعة اندفاع قوية"))
    rr = range(max(0, i2 - PD_LB + 1), i2 + 1)
    top, bot = max(h[k] for k in rr), min(l[k] for k in rr)
    mid = (z["lo"] + z["hi"]) / 2
    if bull and mid < (top + bot) / 2:
        pts += 1
        why.append(("in discount", "في منطقة خصم (رخيصة)"))
    if not bull and mid > (top + bot) / 2:
        pts += 1
        why.append(("in premium", "في منطقة بريميوم (غالية)"))
    if (z["hi"] - z["lo"]) >= 0.3 * a:
        pts += 1
        why.append(("solid zone size", "مقاس المنطقة كويس"))
    if htf:
        if htf["bias"] == z["side"]:
            pts += 2
            why.append(("higher timeframe trend agrees", "اتجاه الفريم الأكبر معاها"))
        elif htf["bias"] == -z["side"]:
            pts -= 2
            why.append(("AGAINST the higher timeframe trend", "ضد اتجاه الفريم الأكبر"))
        if any(x["side"] == z["side"] and x["lo"] <= mid <= x["hi"] for x in htf["zones"]):
            pts += 2
            why.append(("inside a higher-timeframe zone", "جوه منطقة على الفريم الأكبر"))
    grade = next((g for p, g in GRADES if pts >= p), "C")
    return {"points": pts, "grade": grade, "why_en": [w[0] for w in why], "why_ar": [w[1] for w in why]}


def _cols(df):
    return [df[k].astype(float).tolist() for k in ("open", "high", "low", "close")]


def from_df(df, **kw) -> list:
    return find(*_cols(df), **kw)


GRADE_ORDER = {"A+": 0, "A": 1, "B": 2, "C": 3}


def ready(df, tf: str, htf_df=None, mode: str = "edge", min_grade: str = "B") -> list:
    """READY trades on this timeframe: fresh zones (both kinds) whose entry is within NEAR_ATR x ATR of the last close, graded with the
    higher timeframe's context. Best grade first, then newest. Each: {tf, htf, kind, side, lo, hi, plan, grade, points, why_ar, why_en, dist_atr, i2}."""
    o, h, l, c = _cols(df)
    if len(c) < 30:
        return []
    atr = atr_series(h, l, c)
    hx = htf_context(*_cols(htf_df)) if htf_df is not None and len(htf_df) else None
    out = []
    for kind in ("fvg", "ifvg"):
        for z in find(o, h, l, c, kind=kind):
            if z["state"] != "fresh":
                continue
            f = features(z, o, h, l, c, atr=atr, htf=hx)
            if GRADE_ORDER[f["grade"]] > GRADE_ORDER.get(min_grade, 2):
                continue
            p = plan_at_formation(z, h, l, c, mode=mode, atr=atr)
            dist = abs(c[-1] - p["entry"]) / (atr[-1] or 1e-12)
            if dist > NEAR_ATR:
                continue
            out.append({"tf": tf, "htf": HTF_OF.get(tf.lower()), "kind": kind, "side": z["side"], "lo": z["lo"], "hi": z["hi"], "plan": p,
                        "grade": f["grade"], "points": f["points"], "why_ar": f["why_ar"], "why_en": f["why_en"], "dist_atr": round(dist, 2), "i2": z["i2"]})
    out.sort(key=lambda x: (GRADE_ORDER[x["grade"]], -x["i2"]))
    return out


def backtest(df, tf: str, htf_df=None, kinds=("fvg", "ifvg")) -> dict:
    """Replay every BPR in the bars with the signal ledger's own rules (fill from the bar after formation, stop-first, costs, lessons).
    Honest: a BPR is known at i2 and its plan / grade use bars <= i2 only (the higher-timeframe context is today's - a simplification,
    said in the doc). -> {n, rows, stats (all), by_grade {A+: stats, ...}} with the ledger's levels (n < 30 = not evidence)."""
    from modules import signal_ledger as SL
    bars = SL._bars_from_df(df)
    if not bars:
        return {"n": 0, "rows": [], "stats": {}, "by_grade": {}}
    o, h, l, c = _cols(df)
    atr = atr_series(h, l, c)
    hx = htf_context(*_cols(htf_df)) if htf_df is not None and len(htf_df) else None
    sigs = []
    for kind in kinds:
        for z in find(o, h, l, c, kind=kind):
            if z["i2"] + 1 >= len(bars):
                continue
            f = features(z, o, h, l, c, atr=atr, htf=hx)
            p = plan_at_formation(z, h, l, c, atr=atr)
            s = SL.normalize({"src": "bpr", "sub": f"{f['grade']} {kind}", "symbol": "BT", "tf": tf, "dir": "long" if z["side"] > 0 else "short",
                              "entry": p["entry"], "sl": p["stop"], "tps": p["tps"], "t0": bars[z["i2"] + 1][0], "why": f["why_en"]})
            if not s:
                continue
            rv = SL.review(s, bars, SL.tf_ms(tf), now_ms=bars[-1][0] + 10**12)
            if rv:
                s.update(status="graded", review=rv, grade=f["grade"])
                sigs.append(s)
    st = SL.stats(sigs=sigs).get("bpr", {})
    by = {}
    for g in ("A+", "A", "B", "C"):
        rows = [s for s in sigs if s.get("grade") == g]
        if rows:
            by[g] = SL.stats(sigs=rows).get("bpr", {})
    return {"n": len(sigs), "rows": sigs, "stats": st, "by_grade": by, "advice_ar": SL.advice(st, ar=True) if st else []}
