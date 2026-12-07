"""X77 moving-average setups: 5-8-13 trend shift, EMA 9/21 + RSI + MACD, Kell wedge pop, EMA crossback, exhaustion fade.

Rules (numbers, entry / stop / target) are fixed in docs/X77_PREREG_2026-12-06_MA.md: rules to test, not evidence.
find(d): d = closed candles [{t,o,h,l,c,v}], oldest first -> hits, newest first, at most one per id (contract of pic_patterns.find):
  {id, name:[english, arabic], dir, state, entry, stop, target, i, pts:[[bar, price], ...]}
The chart twin is modules/ws/21j_pic_ma.js picMaFind (tests/test_pic_ma_js_parity.py): keep both the same, line by line,
including the order of the arithmetic. Every rule is written once, for the long side; the short side runs it on mirrored candles.
"""
from __future__ import annotations

from modules.pic_patterns import PIC_FRESH, _atr, _ema, _hit, _invert

PIC_MA_MIN = 40
PIC_MA_N = (("pic_ma_ribbon", "5-8-13 trend shift", "تحول الاتجاه 5-8-13"), ("pic_ema_scalp", "EMA 9/21 scalp", "سكالب EMA 9/21"),
            ("pic_wedge_pop", "Wedge pop", "انطلاق الوتد"), ("pic_ema_crossback", "EMA crossback", "ارتداد EMA"),
            ("pic_exhaustion", "Exhaustion fade", "إنهاك الامتداد"))
PIC_MA_IDS = tuple((b + "_long", b + "_short") for b, _, _ in PIC_MA_N)
PIC_MA_NAMES = {}
for _b, _en, _ar in PIC_MA_N:
    PIC_MA_NAMES[_b + "_long"] = [_en + " (long)", _ar + " (شراء)"]
    PIC_MA_NAMES[_b + "_short"] = [_en + " (short)", _ar + " (بيع)"]


def _hl(d, f, t):   # bars of the highest high and the lowest low in f..t (earliest on a tie)
    hi = lo = f
    for j in range(f + 1, t + 1):
        if d[j]["h"] > d[hi]["h"]:
            hi = j
        if d[j]["l"] < d[lo]["l"]:
            lo = j
    return hi, lo


def _up(d):   # RSI(14, Wilder) > 50 = average gain > average loss
    g = l = 0.0
    out = [False]
    for i in range(1, len(d)):
        ch, k = d[i]["c"] - d[i - 1]["c"], min(i, 14)
        g = (g * (k - 1) + max(ch, 0)) / k
        l = (l * (k - 1) + max(-ch, 0)) / k
        out.append(g > l)
    return out


def _ribbon(d, a, e5, e8, e13):   # EMA 5 > 8 > 13 with the close on top, first bar of it, not stacked within 10 bars
    n = len(d)

    def st(j):
        return e5[j] > e8[j] and e8[j] > e13[j]
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        if not (st(i) and d[i]["c"] > e5[i]) or (st(i - 1) and d[i - 1]["c"] > e5[i - 1]):
            continue
        u = -1
        for j in range(i - 1, i - 11, -1):
            if not st(j):
                u = j
                break
        if u < 0:
            continue
        lo = _hl(d, i - 4, i)[1]
        entry = d[i]["c"]
        stop = d[lo]["l"] - 0.25 * a[i]
        U, L = [u, d[u]["c"]], [lo, d[lo]["l"]]
        hit = _hit(d, i, entry, stop, entry + 2 * (entry - stop), ([U, L] if u < lo else [L, U]) + [[i, entry]])
        if hit:
            return hit
    return None


def _scalp(d, a, e9, e21, up, m, sg):   # EMA 9 crosses above EMA 21, RSI > 50, MACD > signal
    n = len(d)
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        if not (e9[i] > e21[i] and e9[i - 1] <= e21[i - 1] and up[i] and m[i] > sg[i]):
            continue
        entry = d[i]["c"]
        hit = _hit(d, i, entry, entry - 1.5 * a[i], entry + 3 * a[i], [[i - 1, e9[i - 1]], [i, e9[i]], [i, entry]])
        if hit:
            return hit
    return None


def _wedge(d, a, e10, e20):   # 8 tightening bars under the EMAs, then a close above both EMAs and the wedge high
    n = len(d)
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        H, L = _hl(d, i - 8, i - 1)
        p, q = _hl(d, i - 8, i - 5), _hl(d, i - 4, i - 1)
        bh, bl, c = d[H]["h"], d[L]["l"], d[i]["c"]
        if bh - bl > 3 * a[i - 1] or d[q[0]]["h"] - d[q[1]]["l"] > d[p[0]]["h"] - d[p[1]]["l"]:
            continue
        if not (c > e10[i] and c > e20[i] and c > bh):
            continue
        m = 0
        for j in range(i - 10, i):
            if d[j]["c"] < e20[j]:
                m += 1
        if m < 5:
            continue
        hit = _hit(d, i, bh, bl, bh + 2 * (bh - bl), ([[H, bh], [L, bl]] if H < L else [[L, bl], [H, bh]]) + [[i, c]])
        if hit:
            return hit
    return None


def _cross(d, a, e10, e20):   # uptrend, a pullback that touches EMA 20 and holds, then a close above EMA 10 and the last high
    n = len(d)
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        entry = d[i]["c"]
        if not (entry > e10[i] and entry > d[i - 1]["h"]):
            continue
        ok, t = True, -1
        for j in range(i - 14, i + 1):
            if e10[j] <= e20[j]:
                ok = False
        for j in range(i - 5, i):
            if d[j]["l"] <= e20[j] + 0.25 * a[j]:
                t = j
                break
        if not ok or t < 0:
            continue
        for j in range(t, i + 1):
            if d[j]["c"] < e20[j] - 0.5 * a[j]:
                ok = False
        lo, hh = _hl(d, t, i)[1], _hl(d, i - 29, i)[0]
        stop, target = d[lo]["l"] - 0.25 * a[i], d[hh]["h"]
        if not ok or target - entry < entry - stop:
            continue
        hit = _hit(d, i, entry, stop, target, [[t, e20[t]], [lo, d[lo]["l"]], [i, entry]])
        if hit:
            return hit
    return None


def _exh(d, a, e10, e20):   # bottom fade: 4 lower closes ending >= 4 ATR under EMA 20, then the first close above the last high
    n = len(d)
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        entry = d[i]["c"]
        if entry <= d[i - 1]["h"]:
            continue
        for r in range(i - 1, i - 4, -1):
            if r < i - 1 and d[r + 1]["c"] > d[r]["h"]:   # an earlier reversal bar: i is not the first
                break
            if not (d[r]["c"] < d[r - 1]["c"] and d[r - 1]["c"] < d[r - 2]["c"] and d[r - 2]["c"] < d[r - 3]["c"]
                    and d[r - 3]["c"] < d[r - 4]["c"] and e20[r] - d[r]["c"] >= 4 * a[r]):
                continue
            lo = _hl(d, r - 4, i)[1]
            stop = d[lo]["l"] - 0.25 * a[i]
            if e10[i] - entry < 0.5 * (entry - stop):
                continue
            hit = _hit(d, i, entry, stop, e10[i], [[r - 4, d[r - 4]["c"]], [lo, d[lo]["l"]], [i, entry]])
            if hit:
                return hit
    return None


def find(d):
    if len(d) < PIC_MA_MIN:
        return []
    out = []
    for inv in (0, 1):
        x = _invert(d) if inv else d
        a, e10, e20, e12, e26 = _atr(x), _ema(x, 10), _ema(x, 20), _ema(x, 12), _ema(x, 26)
        m = [e12[j] - e26[j] for j in range(len(x))]
        hits = (_ribbon(x, a, _ema(x, 5), _ema(x, 8), _ema(x, 13)),
                _scalp(x, a, _ema(x, 9), _ema(x, 21), _up(x), m, _ema([{"c": v} for v in m], 9)),
                _wedge(x, a, e10, e20), _cross(x, a, e10, e20), _exh(x, a, e10, e20))
        for k, h in enumerate(hits):
            if not h:
                continue
            s = -1 if inv else 1
            pid = PIC_MA_IDS[k][inv]
            out.append({"id": pid, "name": PIC_MA_NAMES[pid], "dir": "short" if inv else "long", "state": h["state"],
                        "entry": s * h["entry"], "stop": s * h["stop"], "target": s * h["target"], "i": h["i"],
                        "pts": [[i, s * p] for i, p in h["pts"]]})
    out.sort(key=lambda h: -h["i"])   # stable: ties keep long ids (rule order) before short ids
    return out
