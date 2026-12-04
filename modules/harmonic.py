"""Harmonic pattern finder (XABCD): Gartley, Bat, Butterfly, Crab, Cypher, Deep Crab, Alternate Bat, Shark; plus Three Drives (6 pivots).
Zig-zag pivots -> Fibonacci ratio checks with a tolerance. Mirrors the JS
version in workspace_app.html (keep both in sync)."""
import numpy as np

TOL = 0.06
# name: (B range of XA, C range of AB, D target of XA (or XC for Cypher))
RULES = {
    "Gartley":   dict(b=(0.618, 0.618), c=(0.382, 0.886), d=(0.786, 0.786)),
    "Bat":       dict(b=(0.382, 0.5),   c=(0.382, 0.886), d=(0.886, 0.886)),
    "Butterfly": dict(b=(0.786, 0.786), c=(0.382, 0.886), d=(1.272, 1.618)),
    "Crab":      dict(b=(0.382, 0.618), c=(0.382, 0.886), d=(1.618, 1.618)),
    "Cypher":    dict(b=(0.382, 0.618), cx=(1.272, 1.414), d=(0.786, 0.786)),
    # added 2026-12-03, last in the order so the five above keep every match they had (the lab numbers stay comparable)
    "DeepCrab":  dict(b=(0.886, 0.886), c=(0.382, 0.886), d=(1.618, 1.618)),
    "AltBat":    dict(b=(0.3, 0.382),   c=(0.382, 0.886), d=(1.13, 1.13)),
    # Shark (Carney 2011) on XABCD points (his 0-X-A-B-C): C runs past A (BC = 1.13-1.618 x AB), D comes back
    # 0.886-1.13 of XC and is a 1.618-2.24 extension of BC. Added 2026-12-03, last in the order.
    "Shark":     dict(b=(0.382, 0.618), cb=(1.13, 1.618), d=(0.886, 1.13), bc=(1.618, 2.24)),
}
# Three Drives (6 pivots P0-D1-A-D2-B-D3): two corrections of 0.618-0.786, each followed by a 1.272-1.618 extension drive.
THREE_DRIVES = dict(r=(0.618, 0.786), e=(1.272, 1.618))


def zigzag(h, l, dev=0.012, n=3):
    """alternating pivots [(i, price, 'H'|'L')]; swings smaller than dev are ignored."""
    piv = []
    for i in range(n, len(h) - n):
        if h[i] >= h[i - n:i + n + 1].max():
            piv.append((i, float(h[i]), "H"))
        elif l[i] <= l[i - n:i + n + 1].min():
            piv.append((i, float(l[i]), "L"))
    out = []
    for p in piv:
        if out and out[-1][2] == p[2]:
            if (p[2] == "H" and p[1] > out[-1][1]) or (p[2] == "L" and p[1] < out[-1][1]):
                out[-1] = p
            continue
        if out and abs(p[1] - out[-1][1]) / out[-1][1] < dev:
            continue
        out.append(p)
    return out


def _in(v, rng):
    lo, hi = rng
    return lo * (1 - TOL) <= v <= hi * (1 + TOL)


def _check(X, A, B, C, D):
    """-> pattern name or None for 5 prices (direction inferred from X vs A)."""
    xa = abs(A - X)
    ab = abs(A - B)
    if xa <= 0 or ab <= 0:
        return None
    up = A > X  # X low -> bullish pattern
    s = 1 if up else -1
    if not (s * (B - X) > 0 and s * (A - B) > 0):
        return None
    b = ab / xa
    cab = abs(C - B) / ab
    for name, r in RULES.items():
        if not _in(b, r["b"]):
            continue
        if name == "Cypher":
            if not (s * (C - A) > 0):
                continue
            xc = abs(C - X)
            if not _in(xc / xa, r["cx"]) or not _in(abs(C - D) / xc, r["d"]):
                continue
        elif name == "Shark":
            if not (s * (C - A) > 0 and s * (C - D) > 0):
                continue
            xc, bc = abs(C - X), abs(C - B)
            if not _in(bc / ab, r["cb"]) or not _in(abs(C - D) / xc, r["d"]) or not _in(abs(C - D) / bc, r["bc"]):
                continue
        else:
            if not (s * (A - C) > 0 and s * (C - B) > 0) or not _in(cab, r["c"]):
                continue
            if not _in(abs(A - D) / xa, r["d"]) or s * (D - C) >= 0:
                continue
        return name
    return None


def _fit(X, A, B, C, D, name):
    """0..1 quality of a matched pattern: how close each measured ratio sits to the centre of its rule range
    (1 = exact Fibonacci level, 0 = at the edge of the tolerance); the worst ratio sets the score. Added 2026-10-19 for the lab's quality split."""
    xa, ab = abs(A - X), abs(A - B)
    r = RULES[name]
    pairs = [(ab / xa, r["b"])]
    if name == "Cypher":
        xc = abs(C - X)
        pairs += [(xc / xa, r["cx"]), (abs(C - D) / xc, r["d"])]
    elif name == "Shark":
        xc, bc = abs(C - X), abs(C - B)
        pairs += [(bc / ab, r["cb"]), (abs(C - D) / xc, r["d"]), (abs(C - D) / bc, r["bc"])]
    else:
        pairs += [(abs(C - B) / ab, r["c"]), (abs(A - D) / xa, r["d"])]
    return _score(pairs)


def _score(pairs):
    scores = []
    for v, (lo, hi) in pairs:
        mid = (lo + hi) / 2
        dist = max(0.0, abs(v - mid) - (hi - lo) / 2)
        scores.append(1 - min(1.0, dist / (mid * TOL)))
    return float(min(scores))   # the worst ratio decides: one loose leg makes the whole pattern loose


def three_drives(P0, D1, A, D2, B, D3):
    """-> (dir 'bull'|'bear', fit 0..1) or None. Bull = three drives DOWN (buy at D3); bear = three drives up."""
    s = 1 if P0 > D1 else -1          # s = 1: drives go down
    if not (s * (A - D1) > 0 and s * (D1 - D2) > 0 and s * (B - D2) > 0 and s * (D2 - D3) > 0 and s * (A - B) >= 0):
        return None
    legs = [(abs(A - D1) / abs(P0 - D1), THREE_DRIVES["r"]), (abs(A - D2) / abs(A - D1), THREE_DRIVES["e"]),
            (abs(B - D2) / abs(A - D2), THREE_DRIVES["r"]), (abs(B - D3) / abs(B - D2), THREE_DRIVES["e"])]
    if not all(_in(v, rng) for v, rng in legs):
        return None
    return ("bull" if s > 0 else "bear"), _score(legs)


# AB=CD (4 pivots A-B-C-D) and 5-0 (6 pivots 0-X-A-B-C-D), Carney's ratios. Added 2026-12-04.
ABCD = dict(bc=(0.382, 0.886), cd=(1.13, 2.618), eq=(1.0, 1.0))
FIVE_O = dict(ab=(1.13, 1.618), bc=(1.618, 2.24), d=(0.5, 0.5))


def abcd(A, B, C, D):
    """-> (dir, fit) or None. Bull = A-B falls, C bounces 0.382-0.886, C-D falls 1.13-2.618 x BC and about equal to AB."""
    s = 1 if A > B else -1
    if not (s * (A - C) > 0 and s * (C - B) > 0 and s * (B - D) > 0):
        return None
    ab, bc, cd = abs(A - B), abs(C - B), abs(C - D)
    legs = [(bc / ab, ABCD["bc"]), (cd / bc, ABCD["cd"]), (cd / ab, ABCD["eq"])]
    if not all(_in(v, r) for v, r in legs):
        return None
    return ("bull" if s > 0 else "bear"), _score(legs)


def five_o(P0, X, A, B, C, D):
    """-> (dir, fit) or None. Bull 5-0: B breaks past X (AB = 1.13-1.618 x XA), C runs past A (BC = 1.618-2.24 x AB),
    D comes back 50 % of BC (buy at D)."""
    s = 1 if A > X else -1          # bull: X low, A high, B lower than X, C higher than A, D low
    if not (s * (P0 - X) > 0 and s * (X - B) > 0 and s * (C - A) > 0 and s * (C - D) > 0):
        return None
    xa, ab, bc = abs(A - X), abs(A - B), abs(C - B)
    legs = [(ab / xa, FIVE_O["ab"]), (bc / ab, FIVE_O["bc"]), (abs(C - D) / bc, FIVE_O["d"])]
    if not all(_in(v, r) for v, r in legs):
        return None
    return ("bull" if s > 0 else "bear"), _score(legs)


STOP_PAST_D = {"Butterfly", "Crab", "DeepCrab", "AltBat", "Shark", "ThreeDrives", "ABCD", "FiveO"}   # D is beyond X (or no X): the stop goes past D, not X


def plan(p):
    """Trade plan of a found pattern (same convention as harmPlan in the chart): {side, entry, stop, tps}.
    Entry = D, stop past X (or past D for the extension patterns), targets 0.382 / 0.618 of the last leg and its start.
    A common convention, not a tested rule."""
    pts = [q[1] for q in p["pts"]]
    s = 1 if p["dir"] == "bull" else -1
    D, start = pts[-1], pts[-2]
    leg = abs(start - D)
    span = abs(pts[1] - pts[0]) or leg
    stop = (D - s * 0.1 * span) if p["name"] in STOP_PAST_D else (pts[0] - s * 0.02 * span)
    tps = [D + s * 0.382 * leg, D + s * 0.618 * leg, start]
    return {"side": "long" if s > 0 else "short", "entry": D, "stop": stop, "tps": tps}


def vol_dev(df, k=4.0, lo=0.002, hi=0.04, n=200):
    """Zig-zag swing size from volatility: k x the mean bar range (% of close) over the last n bars, clamped to [lo, hi].
    Same formula as zzDev() in workspace_app.html (keep both in sync). A fixed 1.2 % found no swings on calm markets / small timeframes."""
    h, l, c = df["high"].values[-n:], df["low"].values[-n:], df["close"].values[-n:]
    if not len(c):
        return lo
    rng = (h - l) / np.where(c > 0, c, 1)
    return float(min(hi, max(lo, k * rng.mean())))


def find_harmonics(df, max_age=12, dev=0.012, vol=False):
    """Patterns whose D point is recent. vol=True: swing size from vol_dev() instead of dev.
    -> [{name, dir:'bull'|'bear', pts:[(i,price)]*5, forming:bool, fit:0..1}]"""
    h, l = df["high"].values, df["low"].values
    piv = zigzag(h, l, vol_dev(df) if vol else dev)
    n = len(df)
    res = []
    sets = []
    if len(piv) >= 5:
        sets.append(([(p[0], p[1]) for p in piv[-5:]], False))
    if len(piv) >= 4:  # D = the live price (pattern still completing)
        last = piv[-1]
        cand = (n - 1, float(l[-1]) if last[2] == "H" else float(h[-1]))
        sets.append(([(p[0], p[1]) for p in piv[-4:]] + [cand], True))
    for end in (len(piv), len(piv) - 1):   # Three Drives: six pivots ending at the newest pivot, or at the one before (price already bounced)
        if end < 6:
            continue
        pts = [(q[0], q[1]) for q in piv[end - 6:end]]
        td = three_drives(*[q[1] for q in pts])
        if td and n - 1 - pts[5][0] <= max_age:
            res.append({"name": "ThreeDrives", "dir": td[0], "pts": pts, "forming": False, "fit": round(td[1], 3)})
            break
    for end in (len(piv), len(piv) - 1):   # 5-0: six pivots ending at the newest pivot or the one before
        if end < 6:
            continue
        pts = [(q[0], q[1]) for q in piv[end - 6:end]]
        fo = five_o(*[q[1] for q in pts])
        if fo and n - 1 - pts[5][0] <= max_age:
            res.append({"name": "FiveO", "dir": fo[0], "pts": pts, "forming": False, "fit": round(fo[1], 3)})
            break
    for end in (len(piv), len(piv) - 1):   # AB=CD: four pivots ending at the newest pivot or the one before
        if end < 4:
            continue
        pts = [(q[0], q[1]) for q in piv[end - 4:end]]
        ad = abcd(*[q[1] for q in pts])
        if ad and n - 1 - pts[3][0] <= max_age:
            res.append({"name": "ABCD", "dir": ad[0], "pts": pts, "forming": False, "fit": round(ad[1], 3)})
            break
    for pts, forming in sets:
        if n - 1 - pts[4][0] > max_age:
            continue
        name = _check(*[p[1] for p in pts])
        if name:
            res.append({"name": name, "dir": "bull" if pts[1][1] > pts[0][1] else "bear", "pts": pts, "forming": forming,
                        "fit": round(_fit(*[p[1] for p in pts], name), 3)})
    return res
