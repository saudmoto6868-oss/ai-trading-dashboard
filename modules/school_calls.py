"""Daily calls per school: Elliott, Harmonic, Gann. Each school is its own call, recorded and scored on its own
(owner rule: never merge schools into one forecast). Same plumbing as the baseline (modules/daily_forecast).

Every rule below is written BEFORE any result, and the target is the same 1.5 R for all schools so the 40 % break-even
of the review holds. These are rules to test, not claims of edge: n < 30 is not evidence.

- Elliott (golden zone, wave 2 / wave 4 entry): the newest finished zig-zag leg is the impulse; price has come back into
  0.618-0.786 of it (the golden zone the chart labels) without passing its start. Trade with the leg; stop just past the
  leg's start (Elliott's rule: wave 2 never goes beyond the start of wave 1).
- Harmonic: a pattern (XABCD or Three Drives) completed at D within the last 3 bars and price still on the right side of
  its stop. Entry = last close, stop = the pattern's stop (harmonic.plan).
- Gann (1x1 cross): the 1x1 angle drawn from the newest swing low rises one unit per bar (unit = the mean bar range of
  the last 50 bars). A close back above it within the last 3 bars after being below = long, stop = that swing low.
  Mirror from the newest swing high for shorts.
- Chart patterns (modules/patterns.find): the strongest pattern found today with a textbook bias (head & shoulders first,
  then multiple top / bottom, wedges, triangles, channels). Trade the bias; stop 0.25 ATR beyond the pattern's extreme.
- Candles (modules/candles): a buy (sell) candlestick pattern on the newest bar whose low (high) over its last 3 bars is the
  lowest low (highest high) of the last 20 bars. Stop 0.1 x the average range beyond that extreme. Needs the open price.
"""
import numpy as np
import pandas as pd

from modules import harmonic as hm

RISK_MULT = 1.5
SCHOOLS = ("elliott", "harmonic", "gann", "patterns", "candles")
GOLDEN = (0.618, 0.786)
TOL = 0.03


def _df(rows):
    return pd.DataFrame(rows).rename(columns={"h": "high", "l": "low", "c": "close"})


def _plan(side, entry, stop, why):
    risk = abs(entry - stop)
    if risk <= 0 or (side == "long" and not stop < entry) or (side == "short" and not stop > entry):
        return None
    target = entry + RISK_MULT * risk if side == "long" else entry - RISK_MULT * risk
    return {"side": side, "entry": float(entry), "stop": float(stop), "target": float(target), "why": why}


def _pivots(df, k=4.0):
    return hm.zigzag(df["high"].to_numpy(float), df["low"].to_numpy(float), hm.vol_dev(df, k, 0.002, 0.04))


def elliott_call(rows):
    df = _df(rows)
    zz = _pivots(df)
    if len(zz) < 2:
        return None
    (i0, p0, _), (i1, p1, _) = zz[-2], zz[-1]
    leg = p1 - p0
    if leg == 0:
        return None
    after = df.iloc[i1 + 1:]
    if len(after) and ((leg > 0 and after["low"].min() <= p0) or (leg < 0 and after["high"].max() >= p0)):
        return None            # the leg's start was broken: the count is wrong, no trade
    close = float(df["close"].iloc[-1])
    retr = (p1 - close) / leg
    if not GOLDEN[0] * (1 - TOL) <= retr <= GOLDEN[1] * (1 + TOL):
        return None
    side = "long" if leg > 0 else "short"
    stop = p0 - 0.02 * abs(leg) if leg > 0 else p0 + 0.02 * abs(leg)
    return _plan(side, close, stop, f"golden zone {retr:.3f} of the last leg {p0:.6g} -> {p1:.6g}")


def harmonic_call(rows, max_age=3):
    df = _df(rows)
    close = float(df["close"].iloc[-1])
    for p in hm.find_harmonics(df, max_age=max_age, vol=True):
        if p.get("forming"):
            continue
        pl = hm.plan(p)
        c = _plan(pl["side"], close, pl["stop"], f"{p['name']} {p['dir']} completed at {p['pts'][-1][1]:.6g} (fit {p['fit']})")
        if c:
            return c
    return None


def gann_unit(df, n=50):
    h, l = df["high"].to_numpy(float)[-n:], df["low"].to_numpy(float)[-n:]
    return float(np.mean(h - l)) if len(h) else 0.0


def gann_call(rows, recent=3):
    df = _df(rows)
    zz = _pivots(df)
    unit = gann_unit(df)
    if not zz or unit <= 0:
        return None
    c = df["close"].to_numpy(float)
    n = len(c)
    for i, p, kind in reversed(zz[-2:]):   # the newest low (long) and the newest high (short)
        up = kind == "L"
        line = lambda j: p + unit * (j - i) if up else p - unit * (j - i)   # noqa: E731
        for j in range(max(i + 1, n - recent), n):
            prev, now = c[j - 1], c[j]
            if j - 1 <= i:
                continue
            if up and prev < line(j - 1) and now > line(j) and c[-1] > line(n - 1):
                return _plan("long", c[-1], p, f"close back above the 1x1 from the low {p:.6g} (unit {unit:.4g}/bar)")
            if not up and prev > line(j - 1) and now < line(j) and c[-1] < line(n - 1):
                return _plan("short", c[-1], p, f"close back below the 1x1 from the high {p:.6g} (unit {unit:.4g}/bar)")
    return None


PATTERN_ORDER = ("cp_hs", "cp_ihs", "cp_diamond_top", "cp_diamond_bottom", "cp_island_top", "cp_island_bottom", "cp_bump_top", "cp_bump_bottom", "cp_multi_top", "cp_multi_bottom", "cp_dbl_top", "cp_dbl_bottom", "cp_cup_handle",
                 "cp_round_bottom", "cp_flag_bull", "cp_flag_bear", "cp_pennant_bull", "cp_pennant_bear", "cp_wedge_up", "cp_wedge_dn",
                 "cp_tri_asc", "cp_tri_desc", "cp_channel_up", "cp_channel_dn")


def pattern_call(rows):
    from modules import patterns
    from modules.signals import atr_series
    df = _df(rows)
    df["open"] = df["close"].shift(1).fillna(df["close"])
    found = patterns.find(df)
    atr = float(atr_series(df).iloc[-1]) or 0.0
    close = float(df["close"].iloc[-1])
    for pid in PATTERN_ORDER:
        if pid not in found:
            continue
        label, bias = patterns.PATTERNS[pid]
        ps = [p for ln in found[pid] for p in (ln[1], ln[3])]
        if bias == "buy":
            c = _plan("long", close, min(ps) - 0.25 * atr, f"{label}: textbook buy bias")
        else:
            c = _plan("short", close, max(ps) + 0.25 * atr, f"{label}: textbook sell bias")
        if c:
            return c
    return None


def candle_call(rows):
    from modules import candles
    if len(rows) < 25 or any("o" not in r for r in rows[-25:]):
        return None
    o = [float(r.get("o", r["c"])) for r in rows]
    h = [float(r["h"]) for r in rows]
    lo = [float(r["l"]) for r in rows]
    c = [float(r["c"]) for r in rows]
    i = len(c) - 1
    ids = candles.at(o, h, lo, c, i)
    ar = sum(h[k] - lo[k] for k in range(i - 10, i)) / 10
    for bias, side in (("buy", "long"), ("sell", "short")):
        hit = [k for k in ids if candles.CANDLES[k][2] == bias]
        if not hit:
            continue
        if bias == "buy":
            ext = min(lo[i - 2:])
            if ext > min(lo[i - 19:]):
                continue
            stop = ext - 0.1 * ar
        else:
            ext = max(h[i - 2:])
            if ext < max(h[i - 19:]):
                continue
            stop = ext + 0.1 * ar
        names = ", ".join(candles.CANDLES[k][0] for k in hit)
        cl = _plan(side, c[i], stop, f"{names} at the 20-bar {'low' if bias == 'buy' else 'high'}")
        if cl:
            return cl
    return None


CALLS = {"elliott": elliott_call, "harmonic": harmonic_call, "gann": gann_call, "patterns": pattern_call, "candles": candle_call}


def calls(rows):
    """{school: call or None} for one symbol's daily rows (dicts h, l, c), oldest first."""
    out = {}
    for name, fn in CALLS.items():
        try:
            out[name] = fn(rows)
        except Exception:   # one school failing must not stop the others
            out[name] = None
    return out
