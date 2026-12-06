"""X77 picture detectors: Quasimodo, break and retest, Wyckoff spring / upthrust, base and break on EMA 10 / 20.

Rules (numbers, entry / stop / target) are fixed in docs/X77_PREREG_2026-12-06.md: rules to test, not evidence.
find(d): d = closed candles [{t,o,h,l,c,v}], oldest first -> hits, newest first, at most one per id:
  {id, name:[english, arabic], dir, state, entry, stop, target, i, pts:[[bar, price], ...]}
The chart twin is modules/ws/21i_pic_patterns.js picFind (tests/test_pic_patterns_js_parity.py): keep both the same, line by line,
including the order of the arithmetic (a float that differs in the last bit can flip a "<= 0.25 ATR" test).
Every rule is written once, for the long side; the short side runs the same rule on mirrored candles.
"""
from __future__ import annotations

PIC_W, PIC_FRESH, PIC_MIN = 100, 10, 30
PIC_IDS = (("pic_qm_bottom", "pic_qm_top"), ("pic_retest_long", "pic_retest_short"),
           ("pic_spring", "pic_upthrust"), ("pic_base_break_long", "pic_base_break_short"))
PIC_NAMES = {
    "pic_qm_bottom": ["Quasimodo bottom", "كوازيمودو قاع"], "pic_qm_top": ["Quasimodo top", "كوازيمودو قمة"],
    "pic_retest_long": ["Break and retest (long)", "كسر وإعادة اختبار (شراء)"],
    "pic_retest_short": ["Break and retest (short)", "كسر وإعادة اختبار (بيع)"],
    "pic_spring": ["Wyckoff spring", "سبرينج وايكوف"], "pic_upthrust": ["Wyckoff upthrust", "أبثرست وايكوف"],
    "pic_base_break_long": ["Base and break (long)", "قاعدة وكسر (شراء)"],
    "pic_base_break_short": ["Base and break (short)", "قاعدة وكسر (بيع)"],
}


def _atr(d, n=14):   # = chart cpAtr: simple mean of the true range
    out, s, tr = [], 0.0, []
    for i, b in enumerate(d):
        t = max(b["h"] - b["l"], abs(b["h"] - d[i - 1]["c"]), abs(b["l"] - d[i - 1]["c"])) if i else b["h"] - b["l"]
        tr.append(t)
        s += t
        if i >= n:
            s -= tr[i - n]
        out.append(s / min(i + 1, n))
    return out


def _fractal(d, n=3):   # = chart cpFractal: strictly above the bars before, not below the bars after; H before L on one bar
    out = []
    for i in range(n, len(d) - n):
        H = L = True
        for k in range(i - n, i + n + 1):
            if k == i:
                continue
            if (d[k]["h"] >= d[i]["h"]) if k < i else (d[k]["h"] > d[i]["h"]):
                H = False
            if (d[k]["l"] <= d[i]["l"]) if k < i else (d[k]["l"] < d[i]["l"]):
                L = False
        if H:
            out.append((i, d[i]["h"], "H"))
        if L:
            out.append((i, d[i]["l"], "L"))
    return out


def _zigzag(piv, a):   # = chart cpZigzag: alternating swings, legs >= 1.5 ATR
    zz = []
    for i, p, k in piv:
        last = zz[-1] if zz else None
        if last and last[2] == k:
            if (k == "H" and p > last[1]) or (k == "L" and p < last[1]):
                zz[-1] = (i, p, k)
            continue
        if last and abs(p - last[1]) < 1.5 * a[i]:
            continue
        zz.append((i, p, k))
    return zz


def _ema(d, p):
    e, k, out = d[0]["c"], 2 / (p + 1), []
    for b in d:
        e = e + (b["c"] - e) * k
        out.append(e)
    return out


def _invert(d):
    return [{"o": -b["o"], "h": -b["l"], "l": -b["h"], "c": -b["c"]} for b in d]


def _hit(d, i, entry, stop, target, pts, touch=True):
    """Long hit completed at bar i, or None when a later bar already reached the stop."""
    n = len(d)
    for j in range(i + 1, n):
        if d[j]["l"] <= stop:
            return None
    return {"i": i, "entry": entry, "stop": stop, "target": target, "pts": pts,
            "state": "triggered" if touch and d[n - 1]["c"] > entry else "forming"}


def _qm(d, a, zz):   # Quasimodo bottom: L1, H1, lower low L2, then a close above H1; buy the retest of L1
    n = len(d)
    for k in range(len(zz) - 1, 1, -1):
        L2, H1, L1 = zz[k], zz[k - 1], zz[k - 2]
        if L2[2] != "L" or L2[1] >= L1[1]:
            continue
        i = -1
        for j in range(L2[0] + 1, n):
            if d[j]["c"] > H1[1]:
                i = j
                break
        if i < n - PIC_FRESH:
            continue
        hi, touch = i, False
        for j in range(i + 1, n):
            if d[j]["h"] > d[hi]["h"]:
                hi = j
            if d[j]["l"] <= L1[1]:
                touch = True
        hit = _hit(d, i, L1[1], L2[1] - 0.25 * a[i], d[hi]["h"],
                   [[L1[0], L1[1]], [H1[0], H1[1]], [L2[0], L2[1]], [hi, d[hi]["h"]]], touch)
        if hit:
            return hit
    return None


def _retest(d, a, piv):   # two swing highs at one level, a close above it, then a bullish retest of the level
    n = len(d)
    hs = [p for p in piv if p[2] == "H" and p[0] >= n - PIC_W]
    for qi in range(len(hs) - 1, 0, -1):
        q = hs[qi]
        for pi in range(qi - 1, -1, -1):
            p = hs[pi]
            if q[0] - p[0] < 5 or abs(p[1] - q[1]) > 0.25 * a[q[0]]:
                continue
            lvl = (p[1] + q[1]) / 2
            b = -1
            for j in range(p[0], n):
                if d[j]["c"] > lvl:
                    b = j
                    break
            if b <= q[0]:   # never broken, or a close above the level before the second touch
                continue
            lo = p[0]
            for j in range(p[0], b):
                if d[j]["l"] < d[lo]["l"]:
                    lo = j
            height = lvl - d[lo]["l"]
            if height < a[b]:
                continue
            r, away = -1, d[b]["c"] > lvl + 0.5 * a[b]   # away: price first left the level, so the return is a retest
            for j in range(b + 1, n):
                if d[j]["c"] < lvl - 0.25 * a[j]:
                    break
                if away and abs(d[j]["l"] - lvl) <= 0.25 * a[j] and d[j]["c"] > lvl and d[j]["c"] > d[j]["o"]:
                    r = j
                    break
                if d[j]["c"] > lvl + 0.5 * a[j]:
                    away = True
            if r < n - PIC_FRESH:
                continue
            P, Q, LO = [p[0], p[1]], [q[0], q[1]], [lo, d[lo]["l"]]
            entry = d[r]["c"]
            hit = _hit(d, r, entry, lvl - 0.5 * a[r], entry + height,
                       ([P, LO, Q] if lo < q[0] else [P, Q, LO]) + [[b, d[b]["c"]], [r, d[r]["l"]]])
            if hit:
                return hit
    return None


def _spring(d, a):   # 20-bar range, its low is pierced, a close back inside within 3 bars
    n = len(d)
    for r in range(n - 1, n - PIC_FRESH - 1, -1):
        for p in range(r, r - 4, -1):
            if p < 20:
                continue
            si = ri = p - 20
            for j in range(p - 20, p):
                if d[j]["l"] < d[si]["l"]:
                    si = j
                if d[j]["h"] > d[ri]["h"]:
                    ri = j
            S, R = d[si]["l"], d[ri]["h"]
            if R - S > 6 * a[p - 1] or si > p - 5 or d[p]["l"] >= S:
                continue
            first = -1
            for j in range(p, r + 1):
                if S < d[j]["c"] < R:
                    first = j
                    break
            if first != r:
                continue
            pl = p
            for j in range(p, r + 1):
                if d[j]["l"] < d[pl]["l"]:
                    pl = j
            if S - d[pl]["l"] > 1.5 * a[p - 1]:
                continue
            lo, hi = [si, S], [ri, R]
            hit = _hit(d, r, d[r]["c"], d[pl]["l"], R, ([lo, hi] if si < ri else [hi, lo]) + [[pl, d[pl]["l"]], [r, d[r]["c"]]])
            if hit:
                return hit
    return None


def _base(d, a, e10, e20):   # tight base of 5-15 bars sitting on EMA 10 / 20, then a close above the base high
    n = len(d)
    for b in range(n - 1, n - PIC_FRESH - 1, -1):
        hi = lo = b - 1
        m = 0
        for j in range(b - 1, max(b - 16, -1), -1):
            th = j if d[j]["h"] >= d[hi]["h"] else hi
            tl = j if d[j]["l"] <= d[lo]["l"] else lo
            if d[th]["h"] - d[tl]["l"] > 1.5 * a[b - 1]:
                break
            hi, lo, m = th, tl, b - j
        if m < 5:
            continue
        bh, bl = d[hi]["h"], d[lo]["l"]
        if not (d[b]["c"] > bh and d[b]["c"] > e10[b] and e10[b] > e20[b]):
            continue
        if bl > e10[b - 1] + 0.5 * a[b - 1] or bl < e20[b - 1] - 0.5 * a[b - 1]:
            continue
        ok = True
        for j in range(b - m, b):
            if d[j]["c"] <= e20[j]:
                ok = False
        if not ok:
            continue
        H, L = [hi, bh], [lo, bl]
        hit = _hit(d, b, bh, bl, bh + 2 * (bh - bl), ([H, L] if hi < lo else [L, H]) + [[b, d[b]["c"]]])
        if hit:
            return hit
    return None


def find(d):
    if len(d) < PIC_MIN:
        return []
    out = []
    for inv in (0, 1):
        x = _invert(d) if inv else d
        a, piv = _atr(x), _fractal(x, 3)
        hits = (_qm(x, a, _zigzag(piv, a)), _retest(x, a, piv), _spring(x, a), _base(x, a, _ema(x, 10), _ema(x, 20)))
        for k, h in enumerate(hits):
            if not h:
                continue
            s = -1 if inv else 1
            pid = PIC_IDS[k][inv]
            out.append({"id": pid, "name": PIC_NAMES[pid], "dir": "short" if inv else "long", "state": h["state"],
                        "entry": s * h["entry"], "stop": s * h["stop"], "target": s * h["target"], "i": h["i"],
                        "pts": [[i, s * p] for i, p in h["pts"]]})
    out.sort(key=lambda h: -h["i"])   # stable: ties keep long ids (rule order) before short ids
    return out
