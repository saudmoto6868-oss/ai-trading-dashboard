"""X77 SMC picture detectors: entry models 1-3 (sweep + shift + FVG, + inducement, + OTE), fakeout, flag limit, compression.

Rules (numbers, entry / stop / target) are fixed in docs/X77_PREREG_2026-12-06_SMC.md: rules to test, not evidence.
find(d): d = closed candles [{t,o,h,l,c,v}], oldest first -> hits, newest first, at most one per id (same contract as pic_patterns):
  {id, name:[english, arabic], dir, state, entry, stop, target, i, pts:[[bar, price], ...]}
The chart twin is modules/ws/21k_pic_smc.js picSmcFind (tests/test_pic_smc_js_parity.py): keep both the same, line by line,
including the order of the arithmetic. Every rule is written once, for the long side; the short side runs on mirrored candles.
"""
from __future__ import annotations

from modules.pic_patterns import PIC_FRESH, PIC_MIN, _atr, _fractal, _hit, _invert, _zigzag

PIC_SMC_IDS = ("m1", "m2", "m3", "fakeout", "flag_limit", "compression")
PIC_SMC_NAMES = (("Model 1: sweep + shift + FVG", "نموذج 1: سحب سيولة + تحول + فجوة"), ("Model 2: + inducement", "نموذج 2: + إغراء"),
                 ("Model 3: + OTE", "نموذج 3: + OTE"), ("False breakout", "كسر كاذب"), ("Flag limit", "فلاج ليمت"),
                 ("Compression into a level", "انضغاط نحو مستوى"))
PIC_IDS = tuple(("pic_%s_long" % k, "pic_%s_short" % k) for k in PIC_SMC_IDS)   # same shape as pic_patterns.PIC_IDS
PIC_NAMES = {}
for _k, (_en, _ar) in zip(PIC_IDS, PIC_SMC_NAMES):
    PIC_NAMES[_k[0]] = [_en + " (long)", _ar + " (شراء)"]
    PIC_NAMES[_k[1]] = [_en + " (short)", _ar + " (بيع)"]


def _touch(d, i, e):
    for j in range(i + 1, len(d)):
        if d[j]["l"] <= e:
            return True
    return False


def _lvl(d, a, piv, k, f):   # two pivots of one kind at one level, newest first; f(p, q, level) -> hit or None
    n = len(d)
    ps = [p for p in piv if p[2] == k and p[0] >= n - 60]
    for qi in range(len(ps) - 1, 0, -1):
        for pi in range(qi - 1, -1, -1):
            p, q = ps[pi], ps[qi]
            if q[0] - p[0] < 5 or abs(p[1] - q[1]) > 0.25 * a[q[0]]:
                continue
            h = f(p, q, (p[1] + q[1]) / 2)
            if h:
                return h
    return None


def _models(d, a, piv, piv2):   # sweep of the swing low p, shift above the swing high H, FVG -> [m1, m2, m3]
    n, out = len(d), [None, None, None]
    lows = [p for p in piv if p[2] == "L"]
    k = len(lows) - 1
    while k >= 0 and lows[k][0] >= n - 65:
        p = lows[k]
        k -= 1
        s = r = i = c = -1
        H = None
        for j in range(p[0] + 4, n):
            if d[j]["l"] < p[1]:
                s = j
                break
        if s < 0 or s - p[0] > 40 or (k + 2 < len(lows) and lows[k + 2][0] + 3 < s):
            continue
        for j in range(s, min(s + 4, n)):
            if d[j]["c"] > p[1]:
                r = j
                break
        for q in piv:
            if q[2] == "H" and q[0] + 3 < s:
                H = q
        if r < 0 or not H:
            continue
        for j in range(r, min(s + 16, n)):
            if d[j]["c"] > H[1]:
                i = j
                break
        if i < n - PIC_FRESH:
            continue
        lo, hi, T, ind = s, s, d[s - 1]["h"], False
        for j in range(s, i + 1):
            if d[j]["l"] < d[lo]["l"]:
                lo = j
            if d[j]["h"] > d[hi]["h"]:
                hi = j
        for j in range(i, s + 1, -1):
            if d[j]["l"] - d[j - 2]["h"] >= 0.1 * a[i]:
                c = j
                break
        if c < 0:
            continue
        for j in range(max(s - 40, 0), s):
            if d[j]["h"] > T:
                T = d[j]["h"]
        e = d[c]["l"]
        m, L = (d[c - 2]["h"] + e) / 2, d[hi]["h"] - d[lo]["l"]
        if T <= e:
            continue
        h = _hit(d, i, e, d[lo]["l"] - 0.25 * a[i], T, [[p[0], p[1]], [lo, d[lo]["l"]], [c, e], [i, d[i]["c"]]], _touch(d, i, e))
        if not h:
            continue
        for q in piv2:
            if q[2] == "L" and q[0] > i and q[1] > e:
                for j in range(q[0] + 1, n):
                    if d[j]["l"] < q[1]:
                        ind = True
        if not out[0]:
            out[0] = h
        if not out[1] and ind:
            out[1] = h
        if not out[2] and d[hi]["h"] - 0.79 * L <= m <= d[hi]["h"] - 0.62 * L:
            out[2] = h
        if out[0] and out[1] and out[2]:
            break
    return out


def _fake(d, a, piv):   # two swing lows at one level, a close below it, a close back above within 3 bars
    n = len(d)

    def f(p, q, lvl):
        b = i = -1
        for j in range(q[0] + 4, n):
            if d[j]["c"] < lvl - 0.1 * a[j]:
                b = j
                break
        if b < 0:
            return None
        for j in range(b + 1, min(b + 4, n)):
            if d[j]["c"] > lvl:
                i = j
                break
        if i < n - PIC_FRESH:
            return None
        lo, hi = b, p[0]
        for j in range(b, i + 1):
            if d[j]["l"] < d[lo]["l"]:
                lo = j
        for j in range(p[0], q[0] + 1):
            if d[j]["h"] > d[hi]["h"]:
                hi = j
        e = d[i]["c"]
        if d[hi]["h"] <= e:
            return None
        return _hit(d, i, e, d[lo]["l"] - 0.25 * a[i], d[hi]["h"],
                    [[p[0], p[1]], [hi, d[hi]["h"]], [q[0], q[1]], [lo, d[lo]["l"]], [i, e]])
    return _lvl(d, a, piv, "L", f)


def _flag(d, a, piv):   # base of 3-8 bars under a level of two swing highs, then a close 0.5 ATR above the level
    n = len(d)
    for i in range(n - 1, n - PIC_FRESH - 1, -1):
        hi = lo = i - 1
        m = 0
        for j in range(i - 1, i - 9, -1):
            th = j if d[j]["h"] >= d[hi]["h"] else hi
            tl = j if d[j]["l"] <= d[lo]["l"] else lo
            if d[th]["h"] - d[tl]["l"] > 1.2 * a[i - 1]:
                break
            hi, lo, m = th, tl, i - j
        if m < 3:
            continue
        bh, A, st = d[hi]["h"], a[i - 1], d[lo]["l"] - 0.25 * a[i]

        def f(p, q, lvl):
            if not (q[0] < i - m and d[i]["c"] > lvl + 0.5 * a[i] and bh >= lvl - 0.5 * A and bh <= lvl + 0.25 * A):
                return None
            return _hit(d, i, bh, st, bh + 2 * (bh - st), [[p[0], p[1]], [q[0], q[1]], [hi, bh], [lo, d[lo]["l"]], [i, d[i]["c"]]],
                        _touch(d, i, bh))
        h = _lvl(d, a, piv, "H", f)
        if h:
            return h
    return None


def _comp(d, a, piv, zz):   # lower highs and lower lows with shrinking down-legs, into a prior swing low; zz = swings, no minimum leg
    n = len(d)
    for k in range(len(zz) - 1, 4, -1):
        z = zz[k - 5:k + 1]
        v = [q[1] for q in z]
        if z[5][2] != "L" or not (v[0] > v[2] and v[2] > v[4] and v[1] > v[3] and v[3] > v[5]
                                  and v[0] - v[1] > v[2] - v[3] and v[2] - v[3] > v[4] - v[5]):
            continue
        i, D, lo = -1, None, z[0][0]
        for j in range(z[5][0] + 1, n):
            if d[j]["c"] > v[4]:
                i = j
                break
        if i < n - PIC_FRESH:
            continue
        for q in piv:
            if q[2] == "L" and q[0] < z[0][0] and abs(q[1] - v[5]) <= a[z[5][0]]:
                D = q
        if not D:
            continue
        for j in range(z[0][0], i + 1):
            if d[j]["l"] < d[lo]["l"]:
                lo = j
        e = d[i]["c"]
        h = _hit(d, i, e, d[lo]["l"] - 0.25 * a[i], v[0], [[q[0], q[1]] for q in [D] + list(z) + [[i, e]]]) if e < v[0] else None
        if h:
            return h
    return None


def find(d):
    if len(d) < PIC_MIN:
        return []
    out = []
    for inv in (0, 1):
        x = _invert(d) if inv else d
        a, piv, s = _atr(x), _fractal(x, 3), -1 if inv else 1
        hits = _models(x, a, piv, _fractal(x, 2)) + [_fake(x, a, piv), _flag(x, a, piv), _comp(x, a, piv, _zigzag(piv, [0] * len(x)))]
        for k, h in enumerate(hits):
            if not h:
                continue
            pid = PIC_IDS[k][inv]
            out.append({"id": pid, "name": PIC_NAMES[pid], "dir": "short" if inv else "long", "state": h["state"],
                        "entry": s * h["entry"], "stop": s * h["stop"], "target": s * h["target"], "i": h["i"],
                        "pts": [[i, s * p] for i, p in h["pts"]]})
    out.sort(key=lambda h: -h["i"])   # stable: ties keep rule order, long ids before short ids
    return out
