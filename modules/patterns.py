"""Item 20: Finviz-style chart patterns, detected on our own candles (any market / timeframe), with the lines to draw.

Finviz's pattern set: channel up / down / horizontal, wedge up / down, triangle ascending / descending / symmetrical,
head & shoulders (+ inverse), multiple top / bottom, trendline support / resistance. Finviz does not publish its rules,
so these are this dashboard's own geometric rules:
  * swing pivots = fractal pivots (3 bars each side) inside the last WINDOW bars;
  * upper line = least-squares line through the last 2-3 swing highs, lower line = same through the swing lows;
    a line counts only if every pivot it uses lies within TOL (0.6 ATR) of it and no close between its first pivot and
    now sits more than TOL beyond it (a broken line is a breakout, which the scanner already flags separately);
  * multiple top / bottom use the zigzag swings (legs >= 1.5 ATR), so small wiggles do not count as touches;
  * slope class per line: flat if it moves less than FLAT x ATR over the window, otherwise up / down;
  * parallel = the gap between the lines now is 0.7-1.3x the gap at the pattern start; converging = gap now < 0.75x start.
Shape -> pattern: both up + parallel = channel up, both down + parallel = channel down, both flat = horizontal channel,
both up + converging = wedge up (rising wedge), both down + converging = wedge down (falling wedge), flat top + rising
bottom = triangle ascending, falling top + flat bottom = triangle descending, falling top + rising bottom = symmetrical.
'side' is the usual textbook bias, NOT a measured edge - nothing here has been backtested.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from modules.signals import atr_series, fractal_pivots, invert, zigzag

WINDOW, TOL, FLAT = 100, 0.6, 2.0
PATTERNS = {   # id -> (label, textbook bias)
    "cp_channel_up": ("Channel up", "buy"), "cp_channel_dn": ("Channel down", "sell"), "cp_channel_h": ("Horizontal channel (range)", None),
    "cp_wedge_up": ("Wedge up (rising, bearish)", "sell"), "cp_wedge_dn": ("Wedge down (falling, bullish)", "buy"),
    "cp_tri_asc": ("Triangle ascending", "buy"), "cp_tri_desc": ("Triangle descending", "sell"), "cp_tri_sym": ("Triangle symmetrical", None),
    "cp_hs": ("Head & shoulders", "sell"), "cp_ihs": ("Inverse head & shoulders", "buy"),
    "cp_multi_top": ("Multiple top (3+)", "sell"), "cp_multi_bottom": ("Multiple bottom (3+)", "buy"),
    "cp_tl_support": ("Trendline support (price on the line)", "buy"), "cp_tl_resist": ("Trendline resistance (price on the line)", "sell"),
    # added 2026-12-04 (own geometric rules, see _double / _flag / _cup)
    "cp_dbl_top": ("Double top (neckline broken)", "sell"), "cp_dbl_bottom": ("Double bottom (neckline broken)", "buy"),
    "cp_flag_bull": ("Bull flag", "buy"), "cp_flag_bear": ("Bear flag", "sell"),
    "cp_pennant_bull": ("Bull pennant", "buy"), "cp_pennant_bear": ("Bear pennant", "sell"),
    "cp_cup_handle": ("Cup and handle", "buy"), "cp_round_bottom": ("Rounding bottom", "buy"),
    "cp_broadening": ("Broadening (megaphone)", None),
    "cp_diamond_top": ("Diamond top (broken down)", "sell"), "cp_diamond_bottom": ("Diamond bottom (broken up)", "buy"),
    "cp_island_top": ("Island reversal top", "sell"), "cp_island_bottom": ("Island reversal bottom", "buy"),
    "cp_bump_top": ("Bump-and-run top (line broken)", "sell"), "cp_bump_bottom": ("Bump-and-run bottom (line broken)", "buy"),
}
SHORT = {"cp_channel_up": "Chan↑", "cp_channel_dn": "Chan↓", "cp_channel_h": "Range", "cp_wedge_up": "Wedge↑", "cp_wedge_dn": "Wedge↓",
         "cp_tri_asc": "Tri asc", "cp_tri_desc": "Tri desc", "cp_tri_sym": "Tri sym", "cp_hs": "H&S", "cp_ihs": "Inv H&S",
         "cp_multi_top": "Multi top", "cp_multi_bottom": "Multi bot", "cp_tl_support": "TL sup", "cp_tl_resist": "TL res",
         "cp_dbl_top": "Dbl top", "cp_dbl_bottom": "Dbl bot", "cp_flag_bull": "Flag↑", "cp_flag_bear": "Flag↓",
         "cp_pennant_bull": "Pennant↑", "cp_pennant_bear": "Pennant↓", "cp_cup_handle": "Cup&H", "cp_round_bottom": "Round bot",
         "cp_broadening": "Megaphone", "cp_diamond_top": "Diamond↓", "cp_diamond_bottom": "Diamond↑", "cp_island_top": "Island↓",
         "cp_island_bottom": "Island↑", "cp_bump_top": "Bump↓", "cp_bump_bottom": "Bump↑"}


def _fit(pts):
    x = np.array([p[0] for p in pts], float); y = np.array([p[1] for p in pts], float)
    if len(pts) == 2:
        k = (y[1] - y[0]) / (x[1] - x[0]); return k, y[0] - k * x[0]
    k, b = np.polyfit(x, y, 1); return float(k), float(b)


def _line(df, piv, kind, atr):
    """Best valid line through the last 3 (else 2) pivots of one kind -> (slope, intercept, first index) or None."""
    c = df["close"].values; n = len(df)
    for m in (3, 2):
        pts = [(i, p) for i, p, k in piv if k == kind][-m:]
        if len(pts) < m:
            continue
        k, b = _fit(pts)
        if max(abs(p - (k * i + b)) for i, p in pts) > TOL * atr:
            continue
        i0 = pts[0][0]; xs = np.arange(i0, n); ln = k * xs + b
        beyond = (c[i0:] - ln) if kind == "H" else (ln - c[i0:])
        if (beyond > TOL * atr).any():
            continue
        return k, b, i0
    return None


def _cls(k, atr):
    move = k * WINDOW / atr
    return "flat" if abs(move) < FLAT else ("up" if move > 0 else "down")


def _hs(df, atr):
    """Head & shoulders on the zigzag: H L H L H, head above both shoulders by >= 0.5 ATR, shoulders within
    max(1 ATR, 25% of the head height), the right shoulder <= 25 bars old, the close still above the neckline - 1 ATR."""
    zz = zigzag(df)
    seq = zz[-5:] if zz and zz[-1][2] == "H" else zz[-6:-1]   # a pull-back low after the right shoulder is normal
    if len(seq) < 5 or [k for _, _, k in seq] != ["H", "L", "H", "L", "H"]:
        return None
    (i1, ls, _), (j1, n1, _), (i2, hd, _), (j2, n2, _), (i3, rs, _) = seq
    neck = lambda i: n1 + (n2 - n1) * (i - j1) / (j2 - j1)
    height = hd - neck(i2)
    if not (hd - max(ls, rs) >= 0.5 * atr and abs(ls - rs) <= max(atr, 0.25 * height) and height > 0
            and len(df) - 1 - i3 <= 25 and df["close"].iloc[-1] > neck(len(df) - 1) - atr):
        return None
    last = len(df) - 1
    return [(i1, ls, i2, hd), (i2, hd, i3, rs), (j1, n1, last, neck(last))]


def _double(df, zz, atr, kind):
    """Two equal swing highs (lows) on the zigzag, >= 10 bars apart, the newest <= 30 bars old, and the last close beyond the
    neckline (the swing between them) but not past the measured move. -> lines or None."""
    t = max((j for j in range(2, len(zz)) if zz[j][2] == kind), default=None)
    if t is None:
        return None
    (i0, p0, _), (i1, p1, _), (i2, p2, _) = zz[t - 2], zz[t - 1], zz[t]
    n = len(df); last = n - 1; c = float(df["close"].iloc[-1])
    s = 1 if kind == "H" else -1
    if abs(p2 - p0) > 0.4 * atr or i2 - i0 < 10 or last - i2 > 30:
        return None
    ext = max(p0, p2) if s > 0 else min(p0, p2)
    height = s * (ext - p1)
    if not 0 < s * (p1 - c) < height:   # beyond the neckline, not yet past the measured move
        return None
    return [(i0, p0, i2, p2), (i1, p1, last, p1)]


def _flag(df, atr):
    """Bull flag / pennant: a pole of >= 4 ATR in <= 12 bars ending 5-20 bars ago, then a pause that stays under the pole top,
    gives back <= 50 % of the pole and does not slope up. Pennant = the pause's lines converge (gap now < 0.6 x gap at start).
    -> (kind 'flag' | 'pennant', lines) or None."""
    h, l, c = df["high"].to_numpy(float), df["low"].to_numpy(float), df["close"].to_numpy(float)
    n = len(c); last = n - 1
    if n < 40:
        return None
    lo_i, hi_i = n - 21, n - 6
    iq = lo_i + int(np.argmax(h[lo_i:hi_i + 1]))
    a0 = max(0, iq - 12)
    if iq - a0 < 2:
        return None
    ip = a0 + int(np.argmin(l[a0:iq]))
    pole = h[iq] - l[ip]
    if pole < 4 * atr or iq - ip < 2:
        return None
    seg = slice(iq + 1, n)
    if h[seg].max() > h[iq] + 0.2 * atr or l[seg].min() < h[iq] - 0.5 * pole or c[-1] < h[iq] - 0.5 * pole:
        return None
    xs = np.arange(iq + 1, n, dtype=float)
    ku, bu = _fit(list(zip(xs, h[seg]))); kl, bl = _fit(list(zip(xs, l[seg])))
    if (ku + kl) / 2 > 0.05 * atr:
        return None
    g0, g1 = (ku - kl) * (iq + 1) + bu - bl, (ku - kl) * last + bu - bl
    kind = "pennant" if g0 > 0 and g1 < 0.6 * g0 else "flag"
    return kind, [(ip, float(l[ip]), iq, float(h[iq])), (iq + 1, ku * (iq + 1) + bu, last, ku * last + bu),
                  (iq + 1, kl * (iq + 1) + bl, last, kl * last + bl)]


def _cup(df, atr):
    """Cup: the lowest low of the last 120 bars, a rim on each side >= 10 bars away at about the same height (within 15 % of
    the depth), depth >= 4 ATR, sides within 2x of each other in time, and a round bottom (>= 25 % of the cup's bars in the
    lower third). Handle: 3-20 bars after the right rim that give back <= 50 % of the depth -> 'cup_handle'; price still at the
    right rim (<= 2 bars) -> 'round_bottom'. -> (kind, lines) or None."""
    h, l = df["high"].to_numpy(float), df["low"].to_numpy(float)
    n = len(h); last = n - 1; c = float(df["close"].iloc[-1])
    w0 = max(0, n - 120)
    ib = w0 + int(np.argmin(l[w0:]))
    if ib - 10 < 0 or ib + 10 > last:
        return None
    a0 = max(0, ib - 80)
    il = a0 + int(np.argmax(h[a0:ib])); ir = ib + 1 + int(np.argmax(h[ib + 1:]))
    if ib - il < 10 or ir - ib < 10:
        return None
    depth = min(h[il], h[ir]) - l[ib]
    if depth < 4 * atr or abs(h[il] - h[ir]) > 0.15 * depth or not 0.5 <= (ir - ib) / (ib - il) <= 2:
        return None
    if int((l[il:ir + 1] <= l[ib] + depth / 3).sum()) < 0.25 * (ir - il):
        return None
    lines = [(il, float(h[il]), ir, float(h[ir])), (il, float(h[il]), ib, float(l[ib])), (ib, float(l[ib]), ir, float(h[ir]))]
    m = last - ir
    if m <= 2:
        return "round_bottom", lines
    if 3 <= m <= 20 and l[ir + 1:].min() >= h[ir] - 0.5 * depth and c <= h[ir] + 0.5 * atr:
        return "cup_handle", lines + [(ir, float(h[ir]), last, c)]
    return None


def _diamond(df, atr):
    """Diamond top on the zigzag: H L H L H L, the middle high above both outer highs and the middle low below both outer
    lows by >= 0.5 ATR (widening, then narrowing), the newest swing <= 25 bars old, and the close below the last low but
    not past the measured move (the diamond's height). -> 4 lines or None."""
    zz = zigzag(df)
    seq = zz[-6:] if zz and zz[-1][2] == "L" else zz[-7:-1]
    if len(seq) < 6 or [k for _, _, k in seq] != ["H", "L", "H", "L", "H", "L"]:
        return None
    (a, h0, _), (b, l0, _), (e, h1, _), (f, l1, _), (g, h2, _), (k, l2, _) = seq
    last = len(df) - 1; c = float(df["close"].iloc[-1])
    if not (h1 - max(h0, h2) >= 0.5 * atr and min(l0, l2) - l1 >= 0.5 * atr and last - k <= 25 and l1 - (h1 - l1) < c < l2):
        return None
    return [(a, h0, e, h1), (e, h1, g, h2), (b, l0, f, l1), (f, l1, k, l2)]


def _island(df, atr, look=5, width=10):
    """Island top: a gap up into a group of 1-10 bars (low above the bar before), then a gap down out of it (high below every
    low of the group), the gap-down bar within the last `look` bars. -> [top line, bottom line] of the island or None."""
    h, lo = df["high"].to_numpy(float), df["low"].to_numpy(float)
    n = len(h)
    for b in range(n - 1, max(n - 1 - look, width), -1):
        for a in range(b - 1, max(b - 1 - width, 0), -1):
            if h[b] < lo[a:b].min() and lo[a] > h[a - 1]:
                top, bot = float(h[a:b].max()), float(lo[a:b].min())
                return [(a, top, b - 1, top), (a, bot, b - 1, bot)]
    return None


def _bump(df, atr, lead=30, span=120, step=5):
    """Bump-and-run top (our own measurable reading of Bulkowski's BARR; nothing here is backtested):
    lead-in = `lead` bars with a rising least-squares line through the lows, shifted down under every lead-in low; its
    height H1 = highest lead-in high above the line. Bump = the highest high after the lead-in: >= 2 x H1 and >= 3 ATR above
    the line, climbing at least 1.5x the lead-in slope from where price left the lead-in band. Run = the close is under the
    line now and the first close under it after the bump peak is <= 10 bars old. The lead-in start is tried every `step` bars
    over the last `span` bars, newest first. -> [trend line, bump climb, run] or None."""
    h, lo, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    n = len(c); last = n - 1
    for i0 in range(n - 60, max(0, n - span) - 1, -step):
        e = i0 + lead
        k, b = _fit([(i, lo[i]) for i in range(i0, e)])
        if k <= 0:
            continue
        b -= max(k * i + b - lo[i] for i in range(i0, e))
        ln = lambda i: k * i + b
        h1 = max(h[i] - ln(i) for i in range(i0, e))
        ip = e + int(np.argmax(h[e:last]))
        h2 = h[ip] - ln(ip)
        if h1 <= 0 or h2 < 2 * h1 or h2 < 3 * atr:
            continue
        js = next((j for j in range(ip - 1, e - 1, -1) if h[j] - ln(j) <= h1), e - 1)
        if (h[ip] - h[js]) / (ip - js) < 1.5 * k or c[last] >= ln(last):
            continue
        j1 = next(j for j in range(ip + 1, n) if c[j] < ln(j))
        if last - j1 > 10:
            continue
        return [(i0, ln(i0), last, ln(last)), (js, float(h[js]), ip, float(h[ip])), (ip, float(h[ip]), last, float(c[last]))]
    return None


def find(df: pd.DataFrame) -> dict:
    """-> {pattern id: [(i0, p0, i1, p1), ...] lines in df's own bar indices}. Empty dict when nothing qualifies."""
    if df is None or len(df) < 60:
        return {}
    df = df.reset_index(drop=True); n = len(df)
    atr = float(atr_series(df).iloc[-1]) or 1e-12
    piv = [p for p in fractal_pivots(df, 3) if p[0] >= n - WINDOW]
    out = {}
    up, lo = _line(df, piv, "H", atr), _line(df, piv, "L", atr)
    last, c = n - 1, float(df["close"].iloc[-1])
    seg = lambda L, i0: (i0, L[0] * i0 + L[1], last, L[0] * last + L[1])
    if up and lo:
        i0 = max(min(up[2], lo[2]), n - WINDOW)
        if last - i0 >= 15:
            g0, g1 = (up[0] - lo[0]) * i0 + up[1] - lo[1], (up[0] - lo[0]) * last + up[1] - lo[1]
            su, sl = _cls(up[0], atr), _cls(lo[0], atr)
            pid = None
            if g0 > 0 and g1 > 0:
                r = g1 / g0
                if 0.7 <= r <= 1.3:
                    pid = {("up", "up"): "cp_channel_up", ("down", "down"): "cp_channel_dn", ("flat", "flat"): "cp_channel_h"}.get((su, sl))
                elif r > 1.3:
                    pid = "cp_broadening" if (su, sl) == ("up", "down") else None
                elif r < 0.75:
                    pid = {("up", "up"): "cp_wedge_up", ("down", "down"): "cp_wedge_dn", ("flat", "up"): "cp_tri_asc",
                           ("down", "flat"): "cp_tri_desc", ("down", "up"): "cp_tri_sym"}.get((su, sl))
            if pid:
                out[pid] = [seg(up, i0), seg(lo, i0)]
    # price sitting on a valid trendline (within TOL), whatever the other side does
    if lo and len([1 for i, p, k in piv if k == "L" and i >= lo[2]]) >= 2 and 0 <= c - (lo[0] * last + lo[1]) <= TOL * atr:
        out["cp_tl_support"] = [seg(lo, lo[2])]
    if up and len([1 for i, p, k in piv if k == "H" and i >= up[2]]) >= 2 and 0 <= (up[0] * last + up[1]) - c <= TOL * atr:
        out["cp_tl_resist"] = [seg(up, up[2])]
    # multiple top / bottom: 3+ swing highs (lows) within TOL of each other, price back below (above) them
    zzw = [z for z in zigzag(df) if z[0] >= n - WINDOW]   # only real swings (>= 1.5 ATR legs), not every 3-bar wiggle
    for kind, pid in (("H", "cp_multi_top"), ("L", "cp_multi_bottom")):
        ps = [(i, p) for i, p, k in zzw if k == kind]
        if len(ps) >= 3:
            ref = ps[-1][1]; same = [(i, p) for i, p in ps if abs(p - ref) <= 0.4 * atr]   # tighter than the trendlines: equal highs
            if len(same) >= 3 and same[-1][0] - same[0][0] >= 20 and (c < ref - 0.3 * atr if kind == "H" else c > ref + 0.3 * atr):
                lvl = float(np.mean([p for _, p in same])); out[pid] = [(same[0][0], lvl, last, lvl)]
    zfull = zigzag(df)
    for kind, pid in (("H", "cp_dbl_top"), ("L", "cp_dbl_bottom")):
        multi = "cp_multi_top" if kind == "H" else "cp_multi_bottom"
        d2 = None if multi in out else _double(df, zfull, atr, kind)
        if d2:
            out[pid] = d2
    fl = _flag(df, atr)
    if fl:
        out[f"cp_{fl[0]}_bull"] = fl[1]
    fb = _flag(invert(df), atr)
    if fb:
        out[f"cp_{fb[0]}_bear"] = [(a, -p, b, -q) for a, p, b, q in fb[1]]
    cu = _cup(df, atr)
    if cu:
        out[f"cp_{cu[0]}"] = cu[1]
    dm = _diamond(df, atr)
    if dm:
        out["cp_diamond_top"] = dm
    dmb = _diamond(invert(df), atr)
    if dmb:
        out["cp_diamond_bottom"] = [(a, -p, b, -q) for a, p, b, q in dmb]
    il = _island(df, atr)
    if il:
        out["cp_island_top"] = il
    ilb = _island(invert(df), atr)
    if ilb:
        out["cp_island_bottom"] = [(a, -p, b, -q) for a, p, b, q in ilb]
    bp = _bump(df, atr)
    if bp:
        out["cp_bump_top"] = bp
    bpb = _bump(invert(df), atr)
    if bpb:
        out["cp_bump_bottom"] = [(a, -p, b, -q) for a, p, b, q in bpb]
    hs = _hs(df, atr)
    if hs:
        out["cp_hs"] = hs
    ihs = _hs(invert(df), atr)
    if ihs:
        out["cp_ihs"] = [(a, -p, b, -q) for a, p, b, q in ihs]
    return out
