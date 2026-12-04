"""BPR - Balanced Price Range (ICT), owner 2026-12-04: "two fair value gaps facing each other".

Definition used here (stated on the chart and in docs/BPR.md):
  * FVG (same rule as modules/signals.fvgs_bull): bullish at bar i when low[i] > high[i-2] -> zone (high[i-2], low[i]);
    bearish when high[i] < low[i-2] -> zone (high[i], low[i-2]). Gaps smaller than MIN_FVG_ATR x ATR are ignored.
  * BPR: an FVG of one side, then within MAX_GAP bars an FVG of the OTHER side whose zone overlaps it. The overlap is the BPR.
    Its side is the side of the NEWER gap (bearish gap then bullish gap = bullish BPR = support; the mirror = resistance).
    Overlaps thinner than MIN_OVERLAP_ATR x ATR are ignored. The BPR is known at the close of the newer gap's bar (i2): no repaint.
  * After i2: the first candle whose wick reaches into the zone = the test = the trade, whatever that candle's close does (no hindsight
    filter); a CLOSE beyond the far edge ends the zone ("broken", drawn faded).
  * Plan at the test (rule, not advice): entry = near edge (top of a bullish zone, bottom of a bearish one), stop = far edge
    -/+ STOP_ATR x ATR(at i2), TP1 = 2R, TP2 = the extreme price reached between i2 and the test if it lies beyond TP1, else 3R.
Pure functions; the JS chart indicator (modules/ws/21g_bpr.js) is a port checked by tests/test_bpr_js_parity.py."""
from __future__ import annotations

MAX_GAP = 20
MIN_FVG_ATR = 0.10
MIN_OVERLAP_ATR = 0.05
STOP_ATR = 0.25
ATR_N = 14


def atr_series(h, l, c, n: int = ATR_N) -> list:
    """Wilder-free simple ATR: mean true range of the last n bars (None before n bars)."""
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


def find(o, h, l, c, max_gap: int = MAX_GAP, min_overlap_atr: float = MIN_OVERLAP_ATR, min_fvg_atr: float = MIN_FVG_ATR) -> list:
    """All BPRs in the bars (lists of floats). Each: {i1, i2, side, lo, hi, state: fresh|tested|broken, t (test bar) / b (broken bar), plan}."""
    n = len(c)
    atr = atr_series(h, l, c)
    G = fvgs(h, l, atr, min_fvg_atr)
    out, used = [], set()
    for j, g2 in enumerate(G):
        a = atr[g2["i"]] or 0.0
        for g1 in reversed(G[:j]):   # the nearest older gap of the other side that overlaps
            if g2["i"] - g1["i"] > max_gap:
                break
            if g1["side"] == g2["side"] or g1["i"] in used:
                continue
            lo, hi = max(g1["lo"], g2["lo"]), min(g1["hi"], g2["hi"])
            if hi - lo < max(min_overlap_atr * a, 1e-12):
                continue
            used.add(g1["i"])
            z = {"i1": g1["i"], "i2": g2["i"], "side": g2["side"], "lo": lo, "hi": hi, "state": "fresh", "t": None, "b": None, "plan": None}
            ext = c[g2["i"]]
            bull = z["side"] > 0
            for k in range(g2["i"] + 1, n):
                if z["t"] is None and ((l[k] <= hi) if bull else (h[k] >= lo)):   # first wick into the zone = the test = the trade (whatever the close does: no hindsight filter)
                    z["state"], z["t"] = "tested", k
                    ak = atr[g2["i"]] or a   # the plan is fixed at formation (a resting limit), so only what was known at i2
                    entry = hi if bull else lo
                    stop = lo - STOP_ATR * ak if bull else hi + STOP_ATR * ak
                    r = abs(entry - stop)
                    tp1 = entry + 2 * r if bull else entry - 2 * r
                    tp2 = ext if (ext > tp1 if bull else ext < tp1) else (entry + 3 * r if bull else entry - 3 * r)
                    z["plan"] = {"entry": entry, "stop": stop, "tps": [tp1, tp2]}
                if (c[k] < lo) if bull else (c[k] > hi):   # a close beyond the far edge ends the zone (drawn faded)
                    z["state"], z["b"] = "broken", k
                    break
                if z["t"] is None:
                    ext = max(ext, h[k]) if bull else min(ext, l[k])
            out.append(z)
            break
    return out


def plan_at_formation(z: dict, h, l, c) -> dict:
    """The plan as known when the BPR forms (bar i2): entry near edge, stop far edge -/+ STOP_ATR x ATR(i2), TP1 2R, TP2 3R (the move after
    formation is not known yet). The ledger records this one (chart: CandleChart.bprPlanAt, same rule)."""
    a = atr_series(h, l, c)[z["i2"]] or 0.0
    bull = z["side"] > 0
    entry = z["hi"] if bull else z["lo"]
    stop = z["lo"] - STOP_ATR * a if bull else z["hi"] + STOP_ATR * a
    r = abs(entry - stop)
    return {"entry": entry, "stop": stop, "tps": [entry + 2 * r, entry + 3 * r] if bull else [entry - 2 * r, entry - 3 * r]}


def from_df(df, **kw) -> list:
    return find(df["open"].astype(float).tolist(), df["high"].astype(float).tolist(), df["low"].astype(float).tolist(), df["close"].astype(float).tolist(), **kw)


def backtest(df, tf: str) -> dict:
    """Replay every tested BPR in the bars with the signal ledger's own rules (fill, stop-first, costs, lessons) - honest because a BPR
    is known at the close of its second gap (no repaint). -> {n, rows: [review...], stats} with the ledger's levels (n < 30 = not evidence)."""
    from modules import signal_ledger as SL
    bars = SL._bars_from_df(df)
    if not bars:
        return {"n": 0, "rows": [], "stats": {}}
    sigs = []
    for z in from_df(df):
        if not z["plan"]:
            continue
        s = SL.normalize({"src": "bpr", "sub": "bull" if z["side"] > 0 else "bear", "symbol": "BT", "tf": tf, "dir": "long" if z["side"] > 0 else "short",
                          "entry": z["plan"]["entry"], "sl": z["plan"]["stop"], "tps": z["plan"]["tps"], "t0": bars[min(z["i2"] + 1, len(bars) - 1)][0]})   # the limit rests from the bar after formation
        if not s:
            continue
        rv = SL.review(s, bars, SL.tf_ms(tf), now_ms=bars[-1][0] + 10**12)
        if rv:
            s.update(status="graded", review=rv)
            sigs.append(s)
    st = SL.stats(sigs=sigs).get("bpr", {})
    return {"n": len(sigs), "rows": sigs, "stats": st, "advice_ar": SL.advice(st, ar=True) if st else []}
