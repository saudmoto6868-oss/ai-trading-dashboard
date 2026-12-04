"""Our own order-flow measurements (not a copy of any vendor's indicator).

Everything here is a heuristic written for this dashboard. Each output carries
its inputs so the numbers can be checked and measured later in the strategy lab.
Strength values are percentages of the data inside the window, not win odds.

Inputs
------
trades  : DataFrame with columns ts (seconds), price (float), size (float),
          side ('buy' = aggressor bought, 'sell' = aggressor sold).
candles : DataFrame with columns ts, open, high, low, close, volume (index order = time).
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd


def volume_profile(trades: pd.DataFrame, tick: float, big_mult: float = 3.0) -> dict:
    """Volume and delta per price bin, plus the 'big' bins.

    A bin is big when its volume >= big_mult x the median non-zero bin volume.
    Returns POC (highest-volume bin price), total volume, per-bin rows and the big bins.
    """
    if trades.empty or tick <= 0:
        return {"poc": None, "total": 0.0, "bins": [], "big": []}
    px = np.round(trades["price"].to_numpy() / tick) * tick
    sz = trades["size"].to_numpy(dtype=float)
    sgn = np.where(trades["side"].to_numpy() == "buy", 1.0, -1.0)
    df = pd.DataFrame({"px": px, "vol": sz, "delta": sz * sgn})
    g = df.groupby("px").agg(vol=("vol", "sum"), delta=("delta", "sum")).reset_index()
    med = float(g["vol"][g["vol"] > 0].median()) if (g["vol"] > 0).any() else 0.0
    g["big"] = g["vol"] >= big_mult * med if med > 0 else False
    poc = float(g.loc[g["vol"].idxmax(), "px"])
    bins = [
        {"price": float(r.px), "vol": float(r.vol), "delta": float(r.delta), "big": bool(r.big)}
        for r in g.itertuples()
    ]
    return {
        "poc": poc,
        "total": float(g["vol"].sum()),
        "bins": bins,
        "big": [b for b in bins if b["big"]],
    }


def absorption_events(
    trades: pd.DataFrame,
    window_s: float = 60.0,
    vol_mult: float = 3.0,
    range_pct: float = 0.05,
    min_prints: int = 4,
    tick: float = 0.01,
) -> list[dict]:
    """Heavy volume at one price while the window barely moved.

    Per window (window_s seconds, non-overlapping):
      - level = price bin with the most volume in the window;
      - it counts only if level volume >= vol_mult x median bin volume in the window,
        the window range <= range_pct % of price, and there are >= min_prints prints;
      - strength_pct = level volume / window volume x 100 (share of the window
        traded at that one price);
      - side: the aggressor side that was absorbed. If sells dominate the level
        and price did not fall, buyers absorbed them ('bullish absorption'); if buys
        dominate and price did not rise, 'bearish absorption'.
    """
    if trades.empty:
        return []
    t = trades.sort_values("ts").copy()
    t["bucket"] = np.floor(t["ts"].to_numpy() / window_s).astype(np.int64)
    out: list[dict] = []
    for b, w in t.groupby("bucket", sort=True):
        if len(w) < min_prints:
            continue
        hi, lo = float(w["price"].max()), float(w["price"].min())
        mid = (hi + lo) / 2
        if mid <= 0 or (hi - lo) / mid * 100 > range_pct:
            continue
        w = w.assign(px=np.round(w["price"].to_numpy() / tick) * tick)
        lv = w.groupby("px")["size"].sum()
        if lv.empty or lv.max() <= 0:
            continue
        med = float(lv.median())
        if med <= 0 or lv.max() < vol_mult * med:
            continue
        level = float(lv.idxmax())
        at = w[w["px"] == level]
        buy = float(at.loc[at["side"] == "buy", "size"].sum())
        sell = float(at.loc[at["side"] == "sell", "size"].sum())
        total = float(w["size"].sum())
        first, last = float(w["price"].iloc[0]), float(w["price"].iloc[-1])
        if sell > buy and last >= first:
            side = "bullish"  # sells hit a level, price held
        elif buy > sell and last <= first:
            side = "bearish"  # buys hit a level, price did not rise
        else:
            side = "unclear"
        out.append({
            "ts": float(b * window_s),
            "level": level,
            "strength_pct": round(100 * float(lv.max()) / total, 2) if total > 0 else 0.0,
            "ratio_vs_median": round(float(lv.max()) / med, 2),
            "side": side,
            "range_pct": round((hi - lo) / mid * 100, 4),
            "prints": int(len(w)),
        })
    return out


def order_blocks(candles: pd.DataFrame, atr_n: int = 14, impulse_atr: float = 1.5,
                 break_n: int = 10, rank_n: int = 100) -> list[dict]:
    """Last opposite candle before an impulse that breaks the recent high/low.

    Bullish OB: the last bearish candle before a bullish candle whose body is
    >= impulse_atr x ATR and whose close is above the prior break_n-bar high.
    Bearish OB mirrors it. Strength = mean of two percentiles over the previous
    rank_n bars: volume rank of the impulse candle and displacement rank
    (body / ATR). 0 = weakest, 100 = strongest in that window.
    'mitigated' turns True once a later close trades back through the zone.
    """
    c = candles.reset_index(drop=True)
    if len(c) < max(atr_n, break_n) + 2:
        return []
    h, lo_, cl, op, vol = c["high"], c["low"], c["close"], c["open"], c["volume"]
    tr = pd.concat([h - lo_, (h - cl.shift()).abs(), (lo_ - cl.shift()).abs()], axis=1).max(axis=1)
    atr = tr.rolling(atr_n).mean()
    body = (cl - op).abs()
    out: list[dict] = []
    for i in range(max(atr_n, break_n) + 1, len(c)):
        a = atr.iloc[i]
        if not (a > 0) or math.isnan(a):
            continue
        prev_hi = h.iloc[i - break_n:i].max()
        prev_lo = lo_.iloc[i - break_n:i].min()
        impulse = body.iloc[i] >= impulse_atr * a
        side = None
        if impulse and cl.iloc[i] > op.iloc[i] and cl.iloc[i] > prev_hi:
            side, ob_i = "bullish", _last_opposite(c, i, bearish=True)
        elif impulse and cl.iloc[i] < op.iloc[i] and cl.iloc[i] < prev_lo:
            side, ob_i = "bearish", _last_opposite(c, i, bearish=False)
        else:
            continue
        if ob_i is None:
            continue
        lo_w = max(0, i - rank_n)
        vr = _pct_rank(vol.iloc[lo_w:i].to_numpy(), vol.iloc[i])
        dr = _pct_rank((body / atr).iloc[lo_w:i].to_numpy(), body.iloc[i] / a)
        zone_hi, zone_lo = float(h.iloc[ob_i]), float(lo_.iloc[ob_i])
        out.append({
            "ts_index": int(ob_i),
            "impulse_index": int(i),
            "side": side,
            "zone_high": zone_hi,
            "zone_low": zone_lo,
            "strength_pct": round((vr + dr) / 2, 1),
            "mitigated": _mitigated(c, ob_i, i, side, zone_hi, zone_lo),
        })
    return out


def nearest_target(price: float, direction: str, levels: list[float],
                   atr: float, min_atr: float = 0.5) -> dict | None:
    """Nearest level above (direction 'up') or below ('down') price, at least min_atr away."""
    if atr <= 0:
        return None
    cands = [x for x in levels if (x - price) >= min_atr * atr] if direction == "up" \
        else [x for x in levels if (price - x) >= min_atr * atr]
    if not cands:
        return None
    best = min(cands, key=lambda x: abs(x - price))
    return {"level": float(best), "distance_atr": round(abs(best - price) / atr, 2)}


# ---- helpers -------------------------------------------------------------

def _last_opposite(c: pd.DataFrame, i: int, bearish: bool) -> int | None:
    for j in range(i - 1, max(-1, i - 6), -1):
        is_bear = c["close"].iloc[j] < c["open"].iloc[j]
        if is_bear == bearish:
            return j
    return None


def _pct_rank(hist: np.ndarray, x: float) -> float:
    if len(hist) == 0:
        return 50.0
    return 100.0 * float(np.mean(hist <= x))


def _mitigated(c: pd.DataFrame, ob_i: int, imp_i: int, side: str, hi: float, lo: float) -> bool:
    for j in range(imp_i + 1, len(c)):
        cl = c["close"].iloc[j]
        if side == "bullish" and cl <= lo:
            return True
        if side == "bearish" and cl >= hi:
            return True
        if lo <= cl <= hi:
            return True
    return False
