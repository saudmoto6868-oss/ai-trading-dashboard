"""Strategy lab: every detector tested ON ITS OWN, on real candles, against a random-direction baseline.

Method (one rule for every strategy so they can be compared):
  * walk forward; at every `stride`-th bar run detect_all on the bars known at that moment (last WIN bars);
  * each signal = trade in its own direction: entry = close, stop = 1.5 x ATR14, target = 1.5R (2.25 ATR);
    follow the next bars until stop / target (same bar touching both = STOP, pessimistic) or HORIZON bars (then mark-to-market R);
  * baseline = a random direction at the same bars with the same stop / target (break-even win rate at 1.5R is 40%);
  * one sample per key per COOLDOWN bars (a setup stays 'live' for several bars);
  * conflicts = two detectors pointing opposite ways on the same bar; confluence = how many distinct families agree.
  * a detector passes the evidence gate only with n >= 100, t > 3 versus the random baseline, and net R > 0 overall and in both chronological halves.
Costs / slippage / funding are represented by the planning cost COST_R (default 0.10R); this is an estimate, not a broker quote.
Small samples remain visible for diagnosis but never pass the detector evidence gate.
Run:  python -m modules.strategy_lab [SYMBOLS...]   -> data/strategy_lab.json + STRATEGY_LAB.md
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

from modules.harmonic import find_harmonics
from modules.signals import BEAR, BULL, atr_series, detect_all
from modules.smt import smt_signals, peers_of
from modules.elliott_lab import DEGREES as EW_DEGREES, elliott_signals

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON, OUT_MD = ROOT / "data" / "strategy_lab.json", ROOT / "STRATEGY_LAB.md"
TFS = ("1m", "15m", "1h", "4h", "1d")
HORIZON = {"1m": 60, "5m": 60, "15m": 64, "1h": 48, "4h": 30, "1d": 20}   # 5m added for the Workspace boxes (default chart timeframe); the lab itself still runs TFS without it
BARS = {"1m": 1200, "5m": 1500, "15m": 1500, "1h": 1500, "4h": 1200, "1d": 900}
GZ_BARS = {"15m": 5000, "1h": 5000, "4h": 3000, "1d": 1500}   # longer history for the Gann zone out-of-sample test (more trades)
STOP_ATR, RR, WIN, COOLDOWN, MIN_N = 1.5, 1.5, 400, 6, 30
EDGE_MIN_N = 100  # detector evidence threshold; keep MIN_N=30 for the separate VARHTF diagnostic
# round-trip cost per trade, in units of R (fees + spread + slippage). A rough planning number, not a broker quote:
# 0.10R = a trade whose 1R stop is ~0.2 % away pays ~0.2 % in costs. Override with LAB_COST_R. Every "net" column uses it.
COST_R = float(os.environ.get("LAB_COST_R", "0.10"))
TREND_N = 100   # trend = sign of the return over the last 100 bars (time-series momentum); "with" = signal on the trend side
# owner's market mix (2026-10-19): crypto ~25 %, the rest in priority order gold > oil > dollar (EUR / JPY / GBP as dollar proxies) > US indices > stocks.
# Hyperliquid xyz perps are used for TradFi (no key, 24/7 perpetuals). Stocks: add ids here once verified on the xyz list (see hl_feed.symbols("Stocks")).
SYMBOLS = ("HL:xyz:GOLD", "HL:xyz:SILVER", "HL:xyz:CL", "HL:xyz:BRENTOIL", "HL:xyz:EUR", "HL:xyz:JPY", "HL:xyz:GBP",
           "HL:xyz:SP500", "HL:xyz:XYZ100", "BTC-USDT", "ETH-USDT", "SOL-USDT")
# analysis school of each detector key (fundamental / macro is a context filter here, not a signal)
HARM_AGE = 5   # bars after the D pivot: a pivot needs 3 bars after it to be CONFIRMED (harmonic.zigzag n=3), so a completed pattern is first visible 3 bars after D; max_age=2 (the old value) could never match: the lab had ZERO harmonic rows (found 2026-11-04)
HARM_FIT = 0.7   # harmonic "tight" key: mean ratio fit >= 0.7 (harmonic.py _fit)
SCHOOL = {
    "ma_cross": "Trend (MA)", "ema_stack": "Trend (MA)", "vwap": "Trend (MA)", "donch": "Trend (hedge fund)", "sma1040": "Trend (hedge fund)",
    "turtle55": "Trend (hedge fund)", "ob": "SMC / ICT", "fvg": "SMC / ICT", "breaker": "SMC / ICT", "unicorn": "SMC / ICT", "msb_ob": "SMC / ICT",
    "ote": "Fibonacci", "fib": "Fibonacci", "cisd": "SMC / ICT", "m2022": "SMC / ICT", "sweep": "Liquidity", "liqline": "Liquidity", "zombie": "Liquidity",
    "crt": "Liquidity", "judas": "Time (sessions)", "sess_amd": "Time (sessions)", "orb": "Time (sessions)", "kzs": "Time (sessions)", "po3": "Time (sessions)",
    "harm_gartley": "Harmonic: Gartley", "harm_bat": "Harmonic: Bat", "harm_butterfly": "Harmonic: Butterfly", "harm_crab": "Harmonic: Crab", "harm_cypher": "Harmonic: Cypher",
    "harm_gartley_tight": "Harmonic: Gartley", "harm_bat_tight": "Harmonic: Bat", "harm_butterfly_tight": "Harmonic: Butterfly", "harm_crab_tight": "Harmonic: Crab", "harm_cypher_tight": "Harmonic: Cypher", "ew3": "Elliott wave", "ew5": "Elliott wave", "abc": "Elliott wave", "wavec": "Elliott wave", "rsi_div": "Momentum / divergence",
    "macd_div": "Momentum / divergence", "level": "Levels / breakouts", "breakout": "Levels / breakouts", "ohl_open": "Levels / breakouts",
    "ohl_break": "Levels / breakouts", "tlbreak": "Levels / breakouts", "smt": "Intermarket (SMT)",
    "pa_engulf": "Price action", "pa_pin": "Price action", "pa_inside": "Price action", "pa_star": "Price action", "rect": "Chart patterns (range)", "dbl": "Chart patterns (range)", "wyck": "Wyckoff",
}
SCHOOL.update({"harm_deepcrab": "Harmonic: Deep Crab", "harm_altbat": "Harmonic: Alternate Bat",
               "harm_deepcrab_tight": "Harmonic: Deep Crab", "harm_altbat_tight": "Harmonic: Alternate Bat",
               "harm_shark": "Harmonic: Shark", "harm_shark_tight": "Harmonic: Shark",
               "harm_threedrives": "Harmonic: Three Drives", "harm_threedrives_tight": "Harmonic: Three Drives",
               "harm_abcd": "Harmonic: AB=CD", "harm_abcd_tight": "Harmonic: AB=CD", "harm_fiveo": "Harmonic: 5-0", "harm_fiveo_tight": "Harmonic: 5-0"})   # added 2026-12-03 / 04
for _n in ("gartley", "bat", "butterfly", "crab", "cypher", "deepcrab", "altbat", "shark", "threedrives", "abcd", "fiveo"):   # harmonic on volatility-scaled swings (added 2026-10-19)
    SCHOOL.update({f"harm_vol_{_n}": f"Harmonic: {_n.title()} (vol swings)", f"harm_vol_{_n}_tight": f"Harmonic: {_n.title()} (vol swings)"})
for _d in EW_DEGREES:   # Elliott keys: all three hard rules (r3) or two of three (r2), per degree
    SCHOOL.update({f"ew_r3_{_d}": "Elliott wave", f"ew_r2_{_d}": "Elliott wave"})


def _fetch(sym, tf, bars):
    if sym.startswith("HL:"):
        from modules.hl_feed import get_klines
        return get_klines(sym, tf, bars)
    from modules.backtest_tf import _BAR, fetch_long
    _BAR.setdefault("15m", "15m"); _BAR.setdefault("4h", "4H")
    return fetch_long(sym, tf, bars)


def _outcome(hi, lo, cl, i, d, stop_d, H, rr=None, be=False):
    """R result of a trade opened at close i in direction d (+1 / -1).
    rr = reward multiple of the target (default RR); be = move the stop to entry once price has gone 1R in favour."""
    rr = RR if rr is None else rr
    e = cl[i]; sl = e - d * stop_d; tp = e + d * rr * stop_d; moved = False
    for j in range(i + 1, min(len(cl), i + 1 + H)):
        if (lo[j] <= sl) if d > 0 else (hi[j] >= sl):
            return 0.0 if moved else -1.0
        if (hi[j] >= tp) if d > 0 else (lo[j] <= tp):
            return rr
        if be and not moved and ((hi[j] - e) if d > 0 else (e - lo[j])) >= stop_d:
            sl, moved = e, True
    j = min(len(cl) - 1, i + H)
    return float(np.clip(d * (cl[j] - e) / stop_d, -1.0, rr))


# STOP STUDY (owner 2026-11-03: "most trades hit the stop and then go on to the target - where could the stop sit so it is not reached?").
# Same entries, the target price fixed (RR x STOP_ATR x ATR = 2.25 ATR), only the stop distance changes (in ATR). Every result is in ATR units, so different stops compare fairly.
STOP_K = (1.0, 1.5, 2.0, 2.5, 3.0)


def stop_study(hi, lo, cl, i, d, atr_i, H, rr=None):
    """-> {'stp': {k: pnl in ATR for stop k*ATR}, 'rec': 1 / 0 / None, 'mae': ATR or None}.
    stp: +target distance if the target is hit first, -k if the stop is hit first (a bar touching both counts as the stop), else the close at the horizon clipped to [-k, target].
    rec (stop 1.5 ATR, the lab's base): 1 = the stop was hit and the target was reached LATER inside the same horizon (the owner's case), 0 = stopped and the target never came,
    None = not stopped.  mae: how far (ATR) price went against the trade before the target, for trades that reach the target inside the horizon (None otherwise)."""
    T = (RR if rr is None else rr) * STOP_ATR; e = cl[i]; end = min(len(cl), i + 1 + H); a = atr_i if atr_i > 0 else 1e-12
    adv = np.maximum(0.0, (e - lo[i + 1:end]) / a if d > 0 else (hi[i + 1:end] - e) / a)                    # adverse excursion of each bar (ATR)
    fav = (hi[i + 1:end] - e) / a if d > 0 else (e - lo[i + 1:end]) / a
    hit = np.nonzero(fav >= T)[0]; jt = int(hit[0]) if len(hit) else None                                      # first bar that reaches the target
    out = {}
    for k in STOP_K:
        st = np.nonzero(adv >= k)[0]; js = int(st[0]) if len(st) else None
        if js is not None and (jt is None or js <= jt): out[k] = -k
        elif jt is not None: out[k] = T
        else:
            j = end - 1; out[k] = float(np.clip(d * (cl[j] - e) / a, -k, T)) if j > i else 0.0
    js15 = np.nonzero(adv >= STOP_ATR)[0]; rec = None
    if len(js15):
        rec = 1 if (jt is not None and jt > int(js15[0])) else 0
    mae = float(adv[:jt + 1].max()) if jt is not None and len(adv[:jt + 1]) else None
    return {"stp": out, "rec": rec, "mae": mae}


# exit variants tested on the SAME entries: target multiple and break-even stop (the question: which RR / exit gives the best expectancy)
# (target R, break-even stop, horizon in bars or None = the timeframe's own horizon). "h16" = a 16-bar window: on 15m that is the 4-hour scalp.
VARIANTS = {"rr1.0": (1.0, False), "rr1.5": (1.5, False), "rr2.0": (2.0, False), "rr3.0": (3.0, False), "rr1.5_be": (1.5, True), "rr2.0_be": (2.0, True),
            "rr1.5_h16": (1.5, False, 16), "rr2.0_h16": (2.0, False, 16),
            # Day plan exits (modules/day_plan.py): 50 % off at TP1 (tp1 R), break-even at +be R, a trailing stop 1.5 ATR behind the best price for the runner, final target tp3 R, same horizon.
            # (4th item = a partial + trailing walk, simulated by day_plan.simulate_arrays; trail_only = no partial, the stop only trails)
            "pt_1.5_3": (1.5, False, None, {"tp3": 3.0, "be": 1.0, "trail": 1.5}), "pt_1.0_3": (1.0, False, None, {"tp3": 3.0, "be": 1.0, "trail": 1.5}),
            "pt_1.5_5": (1.5, False, None, {"tp3": 5.0, "be": 1.0, "trail": 1.5}), "trail_only": (99.0, False, None, {"tp3": 5.0, "be": 1.0, "trail": 1.5, "frac": 0.0})}


def _outcome_pt(hi, lo, cl, i, d, stop_d, atr_i, H, v):
    """R of a trade opened at close i under a partial + trailing exit (the Day plan standard): same entry, stop and horizon as _outcome; one COST_R per trade is charged later."""
    from modules.day_plan import simulate_arrays
    cfg = v[3]
    e = cl[i]
    end = min(len(cl), i + 1 + H)
    if end <= i + 1:
        return 0.0
    frac = cfg.get("frac", 0.5)
    tp1 = e + d * v[0] * stop_d
    ex = {"targets": [tp1, e + d * cfg["tp3"] * stop_d], "partial": ({"at": tp1, "fraction": frac} if frac > 0 else None), "be_at": cfg["be"] * stop_d, "trail_atr": cfg["trail"]}
    r = simulate_arrays(hi[i + 1:end], lo[i + 1:end], cl[i + 1:end], d, e, e - d * stop_d, ex, atr_i)["r"]
    return float(np.clip(r, -1.0, cfg["tp3"]))


LOC_N, VOL_N, REG_N = 50, 20, 100
CHAIN = ("htf", "loc", "vol", "reg", "time")   # institution-style layers checked on top of each detector (docs/PIPELINE.md)


def chain_ctx(hi, lo, cl, vol, natr, i):
    """Context known at close i (no look-ahead): position in the last LOC_N-bar range, relative volume, volatility regime."""
    a = max(0, i + 1 - LOC_N); h, l = hi[a:i + 1].max(), lo[a:i + 1].min()
    pos = (cl[i] - l) / (h - l) if h > l else .5
    v0 = vol[max(0, i - VOL_N):i]; rv = vol[i] / v0.mean() if len(v0) and v0.mean() > 0 else 0.0
    r0 = natr[max(0, i - REG_N):i]; r0 = r0[r0 > 0]
    reg = natr[i] / np.median(r0) if len(r0) else 1.0
    return {"pos": float(pos), "rv": float(rv), "reg": float(reg)}


def chain_layers(ctx, d, tr, ses):
    """Which chain layers agree with a trade in direction d. htf = 100-bar trend on its side; loc = long in the discount third /
    short in the premium third of the 50-bar range; vol = bar volume >= 1.2x its 20-bar mean; reg = volatility not dead
    (ATR% >= 0.8x its 100-bar median); time = London or New York session (daily bars: always)."""
    p = ctx["pos"]
    return {"htf": tr == d, "loc": p <= 1 / 3 if d > 0 else p >= 2 / 3, "vol": ctx["rv"] >= 1.2, "reg": ctx["reg"] >= .8,
            "time": ses is None or ses.startswith(("London", "New York"))}


def grade(layers):
    """A+++ = all 5 layers, A+ = 4, A = 3, B = 2, C = 0-1 (same letters as the Setup Card target)."""
    n = sum(bool(layers.get(k)) for k in CHAIN)
    return "A+++" if n == 5 else "A+" if n == 4 else "A" if n == 3 else "B" if n == 2 else "C"


def _peer_slice(pdf, t0, t1):
    """Peer candles that fall inside the walk window [t0, t1] (both frames sorted by time)."""
    tm = pdf["time"]
    return pdf.iloc[tm.searchsorted(t0, "left"):tm.searchsorted(t1, "right")].reset_index(drop=True)


def walk(df, tf, stride=4, seed=0, peers=()):
    """-> list of events {i, key, fam, d, r, base}, plus per-bar groups for conflicts / confluence.
    peers = [(peer_df, label, inverse)] correlated markets for the SMT school (smt.py)."""
    rng = np.random.RandomState(seed)
    hi, lo, cl = (df[c].values for c in ("high", "low", "close"))
    atr = atr_series(df, 14).values
    H, last, events, bars = HORIZON[tf], {}, [], []
    vol = df["volume"].values.astype(float) if "volume" in df else np.zeros(len(df))
    natr = atr / np.where(cl > 0, cl, 1)
    for i in range(150, len(df) - 2, stride):
        win = df.iloc[max(0, i + 1 - WIN):i + 1].reset_index(drop=True)
        sigs, _ = detect_all(win)
        for p in find_harmonics(win, max_age=HARM_AGE):   # XABCD harmonic: completed pattern whose D point is at this bar (school added 2026-10-18)
            if not p.get("forming"):
                hk = "harm_" + str(p.get("name", "?")).lower()
                d = BULL if p["dir"] == "bull" else BEAR
                sigs.append({"key": hk, "family": "Harmonic", "direction": d})
                if p.get("fit", 0) >= HARM_FIT:   # tight-fit subset: every ratio near its Fibonacci level
                    sigs.append({"key": hk + "_tight", "family": "Harmonic", "direction": d})
        for p in find_harmonics(win, max_age=HARM_AGE, vol=True):   # same patterns with volatility-scaled swings (key harm_vol_*; added 2026-10-19)
            if not p.get("forming"):
                hk = "harm_vol_" + str(p.get("name", "?")).lower()
                d = BULL if p["dir"] == "bull" else BEAR
                sigs.append({"key": hk, "family": "Harmonic", "direction": d})
                if p.get("fit", 0) >= HARM_FIT:
                    sigs.append({"key": hk + "_tight", "family": "Harmonic", "direction": d})
        sigs += elliott_signals(win)   # Elliott impulse candidates per degree, scored by rules held (added 2026-10-19)
        for pdf, label, inv in peers:   # SMT: this market vs a correlated peer, over the same window (added 2026-10-19)
            sigs += smt_signals(win, _peer_slice(pdf, win["time"].iloc[0], win["time"].iloc[-1]), label, inv)
        if not sigs or not atr[i] > 0:
            continue
        rb = _outcome(hi, lo, cl, i, 1 if rng.rand() < .5 else -1, STOP_ATR * atr[i], H)
        here = {}
        for s in sigs:
            d = 1 if s["direction"] == BULL else -1
            here.setdefault(s["key"], (d, s["family"]))
        if here:
            bars.append({k: v[0] for k, v in here.items()} | {"_fam": {v[1] + ("+" if v[0] > 0 else "-") for v in here.values()},
                                                              "_r": {d: _outcome(hi, lo, cl, i, d, STOP_ATR * atr[i], H) for d in (1, -1)}})
        tr = int(np.sign(cl[i] - cl[i - TREND_N])) if i >= TREND_N else 0
        ts = df["time"].iloc[i]; hr = ts.hour
        ses = None if tf == "1d" else "Asia 00-07" if hr < 7 else "London 07-12" if hr < 12 else "New York 12-20" if hr < 20 else "Late 20-24"
        dow = ts.strftime("%a")
        ctx = chain_ctx(hi, lo, cl, vol, natr, i)
        for k, (d, fam) in here.items():
            if i - last.get(k, -10**9) < COOLDOWN:
                continue
            last[k] = i
            events.append({"key": k, "fam": fam, "d": d, "i": i, "r": _outcome(hi, lo, cl, i, d, STOP_ATR * atr[i], H), "base": rb,
                           "var": {n: (_outcome_pt(hi, lo, cl, i, d, STOP_ATR * atr[i], atr[i], H, v) if len(v) > 3 else _outcome(hi, lo, cl, i, d, STOP_ATR * atr[i], v[2] if len(v) > 2 else H, rr=v[0], be=v[1])) for n, v in VARIANTS.items()},
                           "trend": "with" if tr == d else "against" if tr else "flat", "ses": ses, "dow": dow,
                           "chain": chain_layers(ctx, d, tr, ses), "oos": i >= len(df) // 2, "ts": int(ts.value // 10**6),
                           "stop": stop_study(hi, lo, cl, i, d, atr[i], H), "mirror": stop_study(hi, lo, cl, i, -d, atr[i], H)})   # ts = signal bar time in ms (the pre-registered tests slice by date)
    return events, bars


def _stat(rs):
    x = np.asarray(rs, float); n = len(x)
    if not n:
        return {"n": 0}
    win = float((x >= RR - 1e-9).mean())
    return {"n": n, "win": round(100 * win, 1), "avgR": round(float(x.mean()), 3), "sumR": round(float(x.sum()), 1)}


def chain_row(name, rs, base, ins, oos):
    """One chain-table row: stats, random-direction baseline, paired t vs random, in-sample vs out-of-sample halves."""
    s = _stat(rs); b = _stat(base); d = np.asarray(rs, float) - np.asarray(base, float)
    t = float(d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))) if len(d) > 2 and d.std() > 0 else 0.0
    return {"key": "*CHAIN*", "school": "Chain", "tf": "all", "side": name, **s, "base_win": b.get("win"), "base_avgR": b.get("avgR"),
            "t": round(t, 2), "is_n": len(ins), "is_avgR": _stat(ins).get("avgR"), "oos_n": len(oos), "oos_avgR": _stat(oos).get("avgR"),
            "edge": bool(s["n"] >= 100 and t > 3 and (_stat(oos).get("avgR") or 0) > 0 and (_stat(ins).get("avgR") or 0) > 0),
            "net": round(s["avgR"] - COST_R, 3) if s.get("avgR") is not None else None}   # net = avgR minus the planning cost per trade (COST_R)


# PRE-REGISTERED hypotheses (frozen 2026-11-01 from the lab run built 2026-11-01 05:05 UTC; docs/PREREG_2026-11-01.md). They were picked from ~1,257 rows of that run,
# so that run's numbers are biased upward: only signals AFTER the cutoff count. Two hypotheses only, parameters never re-tuned on these data.
PREREG_CUTOFF_MS = 1793509500000
PREREG = {"H1 sess_amd + loc": lambda e: e["key"] == "sess_amd" and bool(e["chain"]["loc"]),
          "H2 ohl_open + Late 20-24": lambda e: e["key"] == "ohl_open" and e.get("ses") == "Late 20-24"}
PREREG_GATE = {"n": 100, "t": 3.0}   # pass = n >= 100, t vs random direction > 3, net (after COST_R) > 0 in the whole sample AND in both time halves


def prereg_rows(all_events):
    out = []
    for name, f in PREREG.items():
        ev = [e for _tf, _sym, evs in all_events for e in evs if e.get("ts", 0) > PREREG_CUTOFF_MS and "chain" in e and f(e)]
        ev.sort(key=lambda e: e["ts"]); h = len(ev) // 2
        r = np.array([e["r"] for e in ev], float); b = np.array([e["base"] for e in ev], float)
        net = lambda a: round(float(a.mean()) - COST_R, 3) if len(a) else None
        t = float((r - b).mean() / ((r - b).std(ddof=1) / np.sqrt(len(r)))) if len(r) > 2 and (r - b).std() > 0 else 0.0
        n1, n2 = net(r[:h]), net(r[h:])
        ok = bool(len(r) >= PREREG_GATE["n"] and t > PREREG_GATE["t"] and (net(r) or -1) > 0 and (n1 or -1) > 0 and (n2 or -1) > 0)
        out.append({"key": "*PREREG*", "school": "Pre-registered", "tf": "all", "side": name, "n": len(r), "win": round(100 * float((r >= RR - 1e-9).mean()), 1) if len(r) else None,
                    "avgR": round(float(r.mean()), 3) if len(r) else None, "net": net(r), "t": round(t, 2), "is_n": h, "is_avgR": net(r[:h]), "oos_n": len(r) - h, "oos_avgR": net(r[h:]),
                    "edge": ok, "since": PREREG_CUTOFF_MS})
    return out



def stop_rows(all_events):
    """Rows '*STOP*': per stop distance (and per timeframe) the average result in ATR; the share of stopped trades that reached the target later (and the same for the mirror = opposite direction,
    the yardstick: a random-looking market 'recovers' too); how far winners went against us first (MAE quantiles)."""
    out = []; groups = defaultdict(list)
    for tf, _sym, evs in all_events:
        for e in evs:
            if "stop" in e:
                groups["all"].append(e); groups[tf].append(e)
    for g, evs in groups.items():
        T = RR * STOP_ATR; cost = COST_R * STOP_ATR
        for k in STOP_K:
            x = np.array([e["stop"]["stp"][k] for e in evs], float); m = np.array([e["mirror"]["stp"][k] for e in evs], float); n = len(x)
            net = x - cost; t = float(net.mean() / (net.std(ddof=1) / np.sqrt(n))) if n > 2 and net.std() > 0 else 0.0
            out.append({"key": "*STOP*", "school": "stop-study", "tf": g, "side": f"stop {k} ATR", "n": n, "win": round(100 * float((x >= T - 1e-9).mean()), 1), "stop_pct": round(100 * float((x <= -k + 1e-9).mean()), 1),
                        "avg_atr": round(float(x.mean()), 3), "net_atr": round(float(net.mean()), 3), "mirror_atr": round(float(m.mean()), 3), "avgR": round(float(x.mean()) / STOP_ATR, 3),
                        "net": round(float(net.mean()) / STOP_ATR, 3), "t": round(t, 2), "edge": False})
        sr = [e["stop"]["rec"] for e in evs if e["stop"]["rec"] is not None]; mr = [e["mirror"]["rec"] for e in evs if e["mirror"]["rec"] is not None]
        if sr:
            out.append({"key": "*STOP*", "school": "stop-study", "tf": g, "side": "stopped at 1.5 ATR, target reached later", "n": len(sr), "win": round(100 * float(np.mean(sr)), 1),
                        "mirror_win": round(100 * float(np.mean(mr)), 1) if mr else None, "stopped_share": round(100 * len(sr) / len(evs), 1), "edge": False})
        ma = np.array([e["stop"]["mae"] for e in evs if e["stop"]["mae"] is not None], float)
        if len(ma) >= 10:
            out.append({"key": "*STOP*", "school": "stop-study", "tf": g, "side": "MAE of trades that reached the target (ATR)", "n": len(ma), "p50": round(float(np.percentile(ma, 50)), 2),
                        "p75": round(float(np.percentile(ma, 75)), 2), "p90": round(float(np.percentile(ma, 90)), 2), "edge": False})
    return out


def _net_avg(values):
    """Mean R after the lab's planning cost; None for an empty chronological split."""
    return round(float(np.mean(values)) - COST_R, 3) if len(values) else None


def _passes_evidence_gate(n, t, net, is_net, oos_net):
    """Require adequate sample, strong t-stat vs random, and positive net expectancy in both halves."""
    return bool(n >= EDGE_MIN_N and t > 3 and net is not None and net > 0
                and is_net is not None and is_net > 0
                and oos_net is not None and oos_net > 0)


def var_htf_rows(vht):
    """Exit variant x timeframe x trend side (with / against the 100-bar trend), every detector pooled. If the with-trend
    deficit on 1h / 1m (and against on 4h) keeps its sign under every exit, the exit is not the cause."""
    out = []
    for (n, tf, tr), rs in sorted(vht.items()):
        if tr == "flat" or len(rs) < MIN_N:
            continue
        x = np.asarray(rs, float); sd = x.std(ddof=1) if len(x) > 2 else 0.0
        out.append({"key": "*VARHTF*", "school": "exit", "tf": tf, "side": f"{n} trend-{tr}", "n": len(x), "win": round(100 * float((x > 0).mean()), 1),
                    "avgR": round(float(x.mean()), 3), "net": round(float(x.mean()) - COST_R, 3), "sumR": round(float(x.sum()), 1),
                    "t": round(float(x.mean() / (sd / np.sqrt(len(x)))), 2) if sd > 0 else 0.0})
    return out


def summarize(all_events, all_bars):
    per = defaultdict(list); base = defaultdict(list)
    for tf, sym, ev in all_events:
        for e in ev:
            for g in (((e["key"], "all", "all"), (e["key"], tf, "all"), (e["key"], "all", "long" if e["d"] > 0 else "short"), (e["key"], "all", "trend-" + e["trend"]),
                      ("*ALL*", tf, "trend-" + e["trend"]), ("*ALL*", "all", "trend-" + e["trend"]))
                      + ((("*ALL*", "all", "ses-" + e["ses"]), (e["key"], "all", "ses-" + e["ses"])) if e.get("ses") else ()) + ((("*ALL*", "all", "dow-" + e["dow"]),) if e.get("dow") else ())):
                per[g].append(e["r"]); base[g].append(e["base"])
    chain = defaultdict(lambda: [[], [], [], []])   # r, base, r in-sample half, r out-of-sample half
    for tf, sym, ev in all_events:
        for e in ev:
            if "chain" not in e:
                continue
            g = grade(e["chain"]); gs = ["grade " + g] + ["layer " + k for k in CHAIN if e["chain"][k]] + ["no " + k for k in CHAIN if not e["chain"][k]]
            gs += ["grade " + g + " / " + e["key"]]
            gs += [("loc / " if e["chain"]["loc"] else "no loc / ") + e["key"]]   # docs/PIPELINE.md step 2: does the location layer help THIS detector? (IS/OOS + net of costs in the same row)
            for name in gs + ["all signals"]:
                c = chain[name]; c[0].append(e["r"]); c[1].append(e["base"]); c[3 if e.get("oos") else 2].append(e["r"])
    rows = [chain_row(k, *v) for k, v in chain.items()]
    rows += prereg_rows(all_events)
    rows += stop_rows(all_events)
    var = defaultdict(list); vht = defaultdict(list)
    for tf, sym, ev in all_events:
        for e in ev:
            for n, r in (e.get("var") or {}).items():
                var[(n, "all")].append(r); var[(n, e["key"])].append(r)
                vht[(n, tf, e["trend"])].append(r)   # docs/PREREG_2026-11-01.md side finding: is the htf with/against sign flip driven by the 1.5 ATR / RR 1.5 exit?
    for (n, k), rs in var.items():
        x = np.asarray(rs, float); se = 1.0 / np.sqrt(max(len(x), 1))
        rows.append({"key": "*VAR*" if k == "all" else k, "school": "exit", "tf": "all", "side": n, "n": len(x), "win": round(100 * float((x > 0).mean()), 1),
                     "avgR": round(float(x.mean()), 3), "net": round(float(x.mean()) - COST_R, 3), "sumR": round(float(x.sum()), 1), "t": round(float(x.mean() / (x.std(ddof=1) * se)) if len(x) > 2 and x.std() > 0 else 0.0, 2)})
    rows += var_htf_rows(vht)
    # Build IS/OOS split per (key, tf, side) using the oos flag stored in each event
    per_is = defaultdict(list); per_oos = defaultdict(list)
    for tf, sym, ev in all_events:
        for e in ev:
            for g in (((e["key"], "all", "all"), (e["key"], tf, "all"), (e["key"], "all", "long" if e["d"] > 0 else "short"), (e["key"], "all", "trend-" + e["trend"]),
                      ("*ALL*", tf, "trend-" + e["trend"]), ("*ALL*", "all", "trend-" + e["trend"]))
                      + ((("*ALL*", "all", "ses-" + e["ses"]), (e["key"], "all", "ses-" + e["ses"])) if e.get("ses") else ()) + ((("*ALL*", "all", "dow-" + e["dow"]),) if e.get("dow") else ())):
                (per_oos if e.get("oos") else per_is)[g].append(e["r"])
    for (k, tf, side), rs in per.items():
        s = _stat(rs); b = _stat(base[(k, tf, side)])
        x = np.asarray(rs, float); bx = np.asarray(base[(k, tf, side)], float)
        d = x - bx
        t = round(float(d.mean() / (d.std(ddof=1) / np.sqrt(len(d)))) if len(d) > 2 and d.std() > 0 else 0.0, 2)
        ins = per_is.get((k, tf, side), []); oos_rs = per_oos.get((k, tf, side), [])
        is_stat = _stat(ins); oos_stat = _stat(oos_rs)
        se = 1.0 / np.sqrt(max(s["n"], 1))          # rough: R std ~ 1.2, so 2*se*1.2 ~ 95% band of avgR
        net, is_net, oos_net = _net_avg(rs), _net_avg(ins), _net_avg(oos_rs)
        gate_pass = _passes_evidence_gate(s["n"], t, net, is_net, oos_net)
        rows.append({"key": k, "school": SCHOOL.get(k, "Other"), "tf": tf, "side": side, **s, "base_win": b.get("win"), "base_avgR": b.get("avgR"),
                     "t": t, "net": net, "is_n": len(ins), "is_avgR": is_stat.get("avgR"), "is_net": is_net,
                     "oos_n": len(oos_rs), "oos_avgR": oos_stat.get("avgR"), "oos_net": oos_net,
                     "edge": gate_pass, "gate_pass": gate_pass})
    # conflicts: detectors pointing opposite ways on the same bar
    conf, co = defaultdict(int), defaultdict(int)
    for tf, sym, bars in all_bars:
        for b in bars:
            ks = sorted(k for k in b if not k.startswith("_"))
            for a, c in itertools.combinations(ks, 2):
                co[(a, c)] += 1
                if b[a] != b[c]:
                    conf[(a, c)] += 1
    conflicts = sorted(({"a": a, "b": c, "together": co[(a, c)], "opposite": n, "rate": round(100 * n / co[(a, c)], 1)}
                        for (a, c), n in conf.items() if co[(a, c)] >= 20), key=lambda r: -r["opposite"])[:25]
    # confluence: does agreement of more families help? (net direction = majority of family votes on that bar)
    cfl = defaultdict(list)
    for tf, sym, bars in all_bars:
        for b in bars:
            up = len({f[:-1] for f in b["_fam"] if f.endswith("+")}); dn = len({f[:-1] for f in b["_fam"] if f.endswith("-")})
            if up == dn:
                continue
            d = 1 if up > dn else -1; agree = max(up, dn); against = min(up, dn)
            cfl[f"{min(agree, 4)}{'+' if agree >= 4 else ''} families" + (" (with opposition)" if against else "")].append(b["_r"][d])
    return rows, conflicts, {k: _stat(v) for k, v in sorted(cfl.items())}


GANN_CYC, GANN_TOL, PIV_K = (30, 45, 60, 90, 120, 144, 180), 2, 5


def gann_cycles(hi, lo):
    """Gann time cycles: from every swing pivot (extreme of +-PIV_K bars), is there another pivot within +-GANN_TOL bars of
    pivot + 30/45/60/90/120/144/180 bars MORE often than at ordinary offsets (25..185 bars, away from the Gann numbers)?
    Returns hit counts {gann: [hits, tries], control: [hits, tries]}."""
    hi, lo = np.asarray(hi, float), np.asarray(lo, float); n = len(hi); K = PIV_K
    piv = np.zeros(n, bool)
    for i in range(K, n - K):
        w_h, w_l = hi[i - K:i + K + 1], lo[i - K:i + K + 1]
        piv[i] = hi[i] == w_h.max() or lo[i] == w_l.min()
    cum = np.concatenate([[0], np.cumsum(piv)])
    ctrl = [o for o in range(25, 186) if all(abs(o - g) > 2 * GANN_TOL for g in GANN_CYC)]
    rng = np.convolve(hi - lo, np.ones(14) / 14, mode="same")   # ATR proxy (mean range of 14 bars)
    # shapes with 3..9 sides on the 360-degree cycle: points where >= 3 shapes meet (120 / 180 / 240 / 360 degrees);
    # cycle length = price of one Square-of-9 turn / ATR (the indicator's auto mode), clamped 30..720 bars
    frac = {}
    for sides in range(3, 10):
        for k in range(1, sides + 1):
            f = round(k / sides, 6); frac[f] = frac.get(f, 0) + 1
    strong = [f for f, c in frac.items() if c >= 3]
    out = {"gann": [0, 0], "control": [0, 0], "shapes": [0, 0], "shapes_ctrl": [0, 0]}
    anchors = np.flatnonzero(piv)
    cyc = []
    for a in anchors:
        pa = hi[a] if hi[a] == hi[max(0, a - K):a + K + 1].max() else lo[a]
        turn = abs((np.sqrt(pa) + 2) ** 2 - pa); cyc.append(int(min(720, max(30, round(turn / max(rng[a], 1e-12))))))
    # control = the SAME shape points but with the cycle length of another (random) swing: identical spread of distances,
    # so it only tests whether THIS swing's price-time square matters (a fixed set of other offsets was biased: self-test +2 sigma)
    perm = np.random.default_rng(7).permutation(len(cyc)) if cyc else []
    for ai, a in enumerate(anchors):
        bars, bars_c = cyc[ai], cyc[perm[ai]]
        sh = sorted({int(round(f * bars)) for f in strong})
        sh_ctrl = sorted({int(round(f * bars_c)) for f in strong})
        for grp, offs in (("gann", GANN_CYC), ("control", ctrl), ("shapes", sh), ("shapes_ctrl", sh_ctrl)):
            for o in offs:
                j0, j1 = a + o - GANN_TOL, a + o + GANN_TOL
                if j1 >= n - K:
                    continue
                out[grp][0] += int(cum[j1 + 1] - cum[j0] > 0); out[grp][1] += 1
    return out


SYNODIC, NEW_MOON_REF = 29.530588853, 947182440.0   # mean synodic month (days); a new moon on 2000-01-06 18:14 UTC (unix seconds)


def lunar_split(times, closes):
    """Dichev & Janes (2001) style: daily close-to-close returns of the 15 days around new moons vs the 15 days around full moons.
    -> {"new": [sum, sumsq, n], "full": [...]} (log returns). Phase from the mean synodic month (error < ~0.6 day, fine for 15-day windows)."""
    t = np.asarray([pd_ts.timestamp() for pd_ts in times], float); c = np.asarray(closes, float)
    r = np.diff(np.log(c)); age = ((t[1:] - NEW_MOON_REF) / 86400.0) % SYNODIC
    near_new = (age < SYNODIC / 4) | (age >= 3 * SYNODIC / 4)
    out = {}
    for k, m in (("new", near_new), ("full", ~near_new)):
        x = r[m]; out[k] = [float(x.sum()), float((x ** 2).sum()), int(len(x))]
    return out


def report(rows, conflicts, cfl, meta, gann=None, lunar=None, gzone=None, by_symbol=None):
    ch = [r for r in rows if r["key"] == "*CHAIN*"]; vr = [r for r in rows if r["school"] == "exit"]; pr = [r for r in rows if r["key"] == "*PREREG*"]; sp = [r for r in rows if r["key"] == "*STOP*"]
    rows = [r for r in rows if r["key"] not in ("*CHAIN*", "*PREREG*", "*STOP*") and r["school"] != "exit"]
    ok = [r for r in rows if r["tf"] == "all" and r["side"] == "all" and r["key"] != "*ALL*"]
    ok.sort(key=lambda r: (r.get("gate_pass", False), r["n"] >= EDGE_MIN_N, r.get("avgR", -9)), reverse=True)
    _net = lambda a: "" if a is None else round(a - COST_R, 3)   # owner rule: judge after 0.1R costs
    L = [f"# Strategy lab - real candles ({time.strftime('%Y-%m-%d', time.gmtime(meta['built']))})", "",
         f"Symbols: {', '.join(meta['symbols'])} · timeframes: {', '.join(meta['tfs'])} · stop {STOP_ATR} ATR, target {RR}R, "
         f"break-even win rate {round(100 / (1 + RR))}% · avg R has no costs; the net column takes {COST_R}R per trade off (planning estimate) · detector n < {EDGE_MIN_N} = not evidence.", "",
         "## Every detector on its own (all timeframes)", "", "| rank | key | school | n | win % | avg R | net avg R | random win % | random avg R | IS net (n) | OOS net (n) | t vs random | passes? |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(ok, 1):
        L.append(f"| {i} | {r['key']} | {r['school']} | {r['n']} | {r.get('win')} | {r.get('avgR')} | {r.get('net')} | {r.get('base_win')} | {r.get('base_avgR')} | {r.get('is_net')} ({r.get('is_n')}) | {r.get('oos_net')} ({r.get('oos_n')}) | {r.get('t')} | {'YES' if r.get('gate_pass') else 'NO'} |")
    if sp:
        L += ["", "## Stop study: where should the stop sit? (same entries, target fixed at %.2f ATR, results in ATR, cost %.2f ATR)" % (RR * STOP_ATR, COST_R * STOP_ATR), "",
              "| group | stop | n | target hit % | stopped % | avg ATR | net ATR | mirror avg ATR | t (net vs 0) |", "|---|---|---|---|---|---|---|---|---|"]
        for r in [r for r in sp if r["side"].startswith("stop ") and r["tf"] in ("all", "1h", "4h", "15m", "1d", "1m")]:
            L.append(f"| {r['tf']} | {r['side'][5:]} | {r['n']} | {r['win']} | {r['stop_pct']} | {r['avg_atr']} | {r['net_atr']} | {r['mirror_atr']} | {r['t']:+.2f} |")
        L += ["", "| group | question | n | value |", "|---|---|---|---|"]
        for r in [r for r in sp if not r["side"].startswith("stop ")]:
            v = (f"{r['win']} % reached it later (mirror direction {r.get('mirror_win')} %); {r['stopped_share']} % of all trades were stopped" if "win" in r else f"p50 {r['p50']} · p75 {r['p75']} · p90 {r['p90']}")
            L.append(f"| {r['tf']} | {r['side']} | {r['n']} | {v} |")
        L += ["", "Reading: a stop that is never reached only helps if the AVERAGE (net ATR) goes up, not just the target-hit share; compare with the mirror column (the opposite direction on the same bars).", ""]
    if pr:
        L += ["", "## Pre-registered tests (signals after the freeze date only; docs/PREREG_2026-11-01.md)", "",
              "| hypothesis | n | win % | avg R | net avg R | t vs random | net 1st half (n) | net 2nd half (n) | PASS |", "|---|---|---|---|---|---|---|---|---|"]
        for r in pr:
            L.append(f"| {r['side']} | {r['n']} | {r.get('win')} | {r.get('avgR')} | {r.get('net')} | {r['t']:+.2f} | {r.get('is_avgR')} ({r['is_n']}) | {r.get('oos_avgR')} ({r['oos_n']}) | {'YES' if r['edge'] else ''} |")
        L += ["", f"Gate: n >= {PREREG_GATE['n']}, t > {PREREG_GATE['t']}, net > 0 overall and in both time halves. Under n = {PREREG_GATE['n']} it is not evidence, whatever the numbers say.", ""]
    sch = {}
    for r in ok:
        a = sch.setdefault(r["school"], [0, 0.0]); a[0] += r["n"]; a[1] += r["n"] * (r.get("avgR") or 0)
    L += ["", "## Schools of analysis (all their detectors pooled)", "", "| rank | school | n | avg R |", "|---|---|---|---|"]
    L += [f"| {i} | {k} | {v[0]} | {round(v[1] / v[0], 3)} |" for i, (k, v) in enumerate(sorted(sch.items(), key=lambda kv: -kv[1][1] / max(kv[1][0], 1)), 1)]
    L += ["", "## Best timeframe per detector (n >= %d)" % EDGE_MIN_N, "", "| key | tf | n | win % | avg R | net avg R |", "|---|---|---|---|---|---|"]
    for k in sorted({r["key"] for r in rows}):
        c = [r for r in rows if r["key"] == k and r["tf"] != "all" and r["side"] == "all" and r["n"] >= EDGE_MIN_N]
        if c:
            b = max(c, key=lambda r: r["avgR"]); L.append(f"| {k} | {b['tf']} | {b['n']} | {b['win']} | {b['avgR']} | {_net(b['avgR'])} |")
    L += ["", "## Long vs short", "", "| key | long n | long avg R | short n | short avg R |", "|---|---|---|---|---|"]
    for k in sorted({r["key"] for r in rows}):
        lo_ = next((r for r in rows if r["key"] == k and r["side"] == "long"), {}); sh = next((r for r in rows if r["key"] == k and r["side"] == "short"), {})
        L.append(f"| {k} | {lo_.get('n', 0)} | {lo_.get('avgR')} | {sh.get('n', 0)} | {sh.get('avgR')} |")
    L += ["", "## Trend filter: signal WITH vs AGAINST the 100-bar trend (time-series momentum)", "", "| key | with n | with win % | with avg R | against n | against win % | against avg R |", "|---|---|---|---|---|---|---|"]
    for k in ["*ALL*"] + sorted({r["key"] for r in rows if r["key"] != "*ALL*"}):
        w = next((r for r in rows if r["key"] == k and r["tf"] == "all" and r["side"] == "trend-with"), {}); a = next((r for r in rows if r["key"] == k and r["tf"] == "all" and r["side"] == "trend-against"), {})
        L.append(f"| {k} | {w.get('n', 0)} | {w.get('win')} | {w.get('avgR')} | {a.get('n', 0)} | {a.get('win')} | {a.get('avgR')} |")
    L += ["", "## Time of day (UTC session, intraday bars) and weekday - every detector pooled", "", "| when | n | win % | avg R |", "|---|---|---|---|"]
    for r in sorted((r for r in rows if r["key"] == "*ALL*" and r["side"].startswith(("ses-", "dow-"))), key=lambda r: r["side"]):
        L.append(f"| {r['side'][4:]} | {r['n']} | {r.get('win')} | {r.get('avgR')} |")
    if ch:
        L += ["", "## Chain grades (docs/PIPELINE.md): every detector signal tagged with 5 context layers - htf trend, location (discount/premium), "
              "volume, volatility regime, session", "",
              "Gate for a grade to count: n >= 100, t > 3 vs random direction, avg R > 0 in BOTH halves (first half = in-sample, second half = out-of-sample).", "",
              "| group | n | win % | avg R | random avg R | t | 1st half n | 1st half avg R | 2nd half n | 2nd half avg R | passes gate |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        order = ["all signals"] + [f"grade {g}" for g in ("A+++", "A+", "A", "B", "C")] + [f"layer {k}" for k in CHAIN] + [f"no {k}" for k in CHAIN]
        top = sorted((r for r in ch if " / " in r["side"] and r["n"] >= EDGE_MIN_N), key=lambda r: -r["avgR"])[:15]
        for r in [next((r for r in ch if r["side"] == o), None) for o in order] + top:
            if r:
                L.append(f"| {r['side']} | {r['n']} | {r.get('win')} | {r.get('avgR')} | {r.get('base_avgR')} | {r['t']:+.2f} | {r['is_n']} | {r['is_avgR']} | "
                         f"{r['oos_n']} | {r['oos_avgR']} | {'YES' if r['edge'] else ''} |")
    L += ["", "## Conflicts (pointing opposite ways on the same bar)", "", "| a | b | together | opposite | % |", "|---|---|---|---|---|"]
    L += [f"| {c['a']} | {c['b']} | {c['together']} | {c['opposite']} | {c['rate']} |" for c in conflicts]
    L += ["", "## Confluence: more agreeing families = better?", "", "| agreeing families | n | win % | avg R |", "|---|---|---|---|"]
    L += [f"| {k} | {v['n']} | {v.get('win')} | {v.get('avgR')} |" for k, v in cfl.items()]
    if gann:
        L += ["", f"## Gann time cycles: another swing pivot within +-{GANN_TOL} bars of pivot + {'/'.join(map(str, GANN_CYC))} bars vs ordinary offsets", "",
              "| tf | Gann hit % | Gann tries | ordinary hit % | ordinary tries | difference (sigma) |", "|---|---|---|---|---|---|"]
        for tf, g in gann.items():
            (h1, n1), (h0, n0) = g["gann"], g["control"]
            if not n1 or not n0:
                continue
            p1, p0 = h1 / n1, h0 / n0; se = np.sqrt(p0 * (1 - p0) / n1) or 1
            L.append(f"| {tf} | {100 * p1:.1f} | {n1} | {100 * p0:.1f} | {n0} | {(p1 - p0) / se:+.1f} |")
            if g.get("shapes") and g["shapes"][1] and g.get("shapes_ctrl") and g["shapes_ctrl"][1]:
                (h2, n2), (h3, n3) = g["shapes"], g["shapes_ctrl"]; q2, q3 = h2 / n2, h3 / n3; se2 = np.sqrt(q3 * (1 - q3) / n2) or 1
                L.append(f"| {tf} shapes 120/180/240/360 deg | {100 * q2:.1f} | {n2} | {100 * q3:.1f} | {n3} | {(q2 - q3) / se2:+.1f} |")
        L.append(""); L.append("Rough sigma (overlapping tries). Above +3 on several timeframes would be evidence for Gann timing; around 0 = ordinary offsets. Random-walk self-tests: fixed counts -1.2; shapes (control = same points with the cycle length of another swing) +0.4 to +2.5 over 4 seeds, so only > +3 on several timeframes counts.")
    if gzone:
        L += ["", "## Gann zone trades OUT OF SAMPLE (walk-forward: grid refitted on everything before each 10 % slice of the last half, traded only in that slice; Workspace rule incl. time stop)", "",
              "| tf | trades | win % | avg R | random-direction avg R | difference (t) |", "|---|---|---|---|---|---|"]
        for tf, rs in sorted(gzone.items()):
            if not rs:
                continue
            a = np.asarray(rs, float); r1, r0 = a[:, 0], a[:, 1]; dlt = r1 - r0; t = dlt.mean() / (dlt.std(ddof=1) / np.sqrt(len(dlt))) if len(dlt) > 1 and dlt.std() > 0 else 0.0
            L.append(f"| {tf} | {len(a)} | {100 * (r1 > 0).mean():.1f} | {r1.mean():+.3f} | {r0.mean():+.3f} | {t:+.2f} |")
        L.append("")
        L.append("Random-walk self-test (walk-forward, 6 x 5000 bars): +0.07R vs random -0.02R, t +0.65 (198 trades) - so only t > +3 with n >= 100 on several timeframes counts as evidence. No costs.")
    if lunar and lunar.get("new", [0, 0, 0])[2] and lunar.get("full", [0, 0, 0])[2]:
        (s1, q1, n1), (s2, q2, n2) = lunar["new"], lunar["full"]; m1, m2 = s1 / n1, s2 / n2
        v1, v2 = max(q1 / n1 - m1 ** 2, 1e-18), max(q2 / n2 - m2 ** 2, 1e-18); t = (m1 - m2) / np.sqrt(v1 / n1 + v2 / n2)
        L += ["", "## Gann astro: lunar phase (daily bars, all symbols pooled; Dichev & Janes 2001 found new-moon days about twice the full-moon days)", "",
              "| window | days | mean daily return % |", "|---|---|---|",
              f"| 15 days around new moon | {n1} | {100 * m1:.3f} |", f"| 15 days around full moon | {n2} | {100 * m2:.3f} |",
              "", f"Difference t = {t:+.2f} (|t| > 2 would be a hint, > 3 evidence; overlapping symbols are correlated, so this is generous)."]
    if vr:
        L += ["", "## Exit variants on the SAME entries (RR and break-even stop)", "",
              "Which target / exit gives the best expectancy. Break-even break = win rate needed = 1/(1+RR). t = mean R vs 0 (paired across the same entries, roughly). "
              "Only the totals below are for the whole pool; per-detector rows are in the JSON.", "",
              f"Costs: {COST_R}R per trade assumed (net column = avg R - costs). Costs are a planning estimate, not measured.", "",
              "| exit | n | win % | avg R | net avg R (after costs) | total R | t |", "|---|---|---|---|---|---|---|"]
        L += [f"| {r['side']} | {r['n']} | {r['win']} | {r['avgR']} | {r['net']} | {r['sumR']} | {r['t']:+.2f} |" for r in vr if r["key"] == "*VAR*"]
        vh = [r for r in vr if r["key"] == "*VARHTF*"]
        if vh:
            L += ["", "## Exit variant x timeframe x trend (is the htf sign flip caused by the exit? docs/PREREG_2026-11-01.md)", "",
                  "Same entries, every detector pooled. If 'with' stays below 'against' on 1h / 1m under every exit, the exit is not the cause.", "",
                  "| tf | exit | with n | with avg R | with t | against n | against avg R | against t |", "|---|---|---|---|---|---|---|---|"]
            ix = {(r["tf"], r["side"]): r for r in vh}
            for tf in sorted({r["tf"] for r in vh}):
                for n in VARIANTS:
                    w, a = ix.get((tf, n + " trend-with")), ix.get((tf, n + " trend-against"))
                    if w and a:
                        L.append(f"| {tf} | {n} | {w['n']} | {w['avgR']} | {w['t']:+.2f} | {a['n']} | {a['avgR']} | {a['t']:+.2f} |")
    if by_symbol:
        L += ["", "## Per market (each market alone, all timeframes, all sides; same gate, not evidence on its own)", "",
              "Gate for a row to count: n >= 100, t > 3, net > 0 overall and in both halves (costs as above).", "",
              "| market | key | n | avg R | net avg R | t | 1st half net | 2nd half net |", "|---|---|---|---|---|---|---|---|"]
        for sym, rs in by_symbol.items():
            for r in sorted(rs, key=lambda r: -(r.get("t") or 0))[:5]:
                L.append(f"| {sym} | {r['key']} | {r['n']} | {r.get('avgR')} | {r.get('net')} | {r.get('t')} | {r.get('is_avgR')} | {r.get('oos_avgR')} |")
    return "\n".join(L) + "\n"


def run(symbols=SYMBOLS, tfs=TFS, stride=4, fetch=_fetch, log=print):
    evs, brs, done, gann, lunar, gzone = [], [], [], {}, {"new": [0.0, 0.0, 0], "full": [0.0, 0.0, 0]}, {}
    from modules.gann_lab import trade_test
    grng = np.random.default_rng(11)
    peer_cache = {}

    def peers_for(sym, tf):
        """Correlated markets of `sym` that are in this run's universe, fetched once per (market, tf)."""
        out = []
        for p, inv in peers_of(sym):
            if p not in symbols:
                continue
            if (p, tf) not in peer_cache:
                try:
                    peer_cache[(p, tf)] = fetch(p, tf, BARS[tf]).reset_index(drop=True)
                except Exception as e:
                    log(f"smt peer {p} {tf}: {type(e).__name__} {e}")
                    peer_cache[(p, tf)] = None
            if peer_cache[(p, tf)] is not None:
                out.append((peer_cache[(p, tf)], p, inv))
        return out

    for sym in symbols:
        for tf in tfs:
            t0 = time.time()
            try:
                df = fetch(sym, tf, BARS[tf])
            except Exception as e:
                log(f"skip {sym} {tf}: {type(e).__name__} {e}")
                continue
            if df is None or len(df) < 300:
                log(f"skip {sym} {tf}: too few candles"); continue
            ev, br = walk(df.reset_index(drop=True), tf, stride, peers=peers_for(sym, tf))
            evs.append((tf, sym, ev)); brs.append((tf, sym, br)); done.append(f"{sym} {tf}")
            g = gann_cycles(df["high"].values, df["low"].values); acc = gann.setdefault(tf, {"gann": [0, 0], "control": [0, 0], "shapes": [0, 0], "shapes_ctrl": [0, 0]})
            for k in acc:
                acc[k][0] += g[k][0]; acc[k][1] += g[k][1]
            if tf in GZ_BARS:
                try:
                    dz = df
                    try:
                        dz = fetch(sym, tf, GZ_BARS[tf]) if GZ_BARS[tf] > len(df) else df
                    except Exception as e:
                        log(f"gann zone long fetch {sym} {tf}: {type(e).__name__} - using {len(df)} bars")
                    gzone.setdefault(tf, []).extend(trade_test(dz.reset_index(drop=True), grng))
                except Exception as e:
                    log(f"gann zone {sym} {tf}: {type(e).__name__} {e}")
            if tf == "1d":
                lu = lunar_split(list(df["time"]), df["close"].values)
                for k in lunar:
                    lunar[k] = [lunar[k][j] + lu[k][j] for j in range(3)]
            log(f"{sym} {tf}: {len(df)} bars, {len(ev)} signals, {time.time() - t0:.0f}s")
    rows, conflicts, cfl = summarize(evs, brs)
    # safety: edge=True requires a computed t-stat; any row without one is labelled as no-edge
    # (happens when JSON is loaded from a previous run that pre-dates t-stat computation)
    for _r in rows:
        if _r.get("edge") and _r.get("t") is None:
            _r["edge"] = False
    meta = {"built": int(time.time()), "symbols": list(symbols), "tfs": list(tfs), "series": done, "stop_atr": STOP_ATR, "rr": RR}
    # per market: the same summary, one market at a time (all timeframes, all sides); the gate is unchanged
    by_symbol = {}
    for sym in symbols:
        ev_s = [e for e in evs if e[1] == sym]; br_s = [b for b in brs if b[1] == sym]
        if not ev_s:
            continue
        srows, _c, _f = summarize(ev_s, br_s)
        by_symbol[sym] = [r for r in srows if r["tf"] == "all" and r["side"] == "all" and not r["key"].startswith("*")]
    return {"meta": meta, "rows": rows, "by_symbol": by_symbol, "conflicts": conflicts, "confluence": cfl, "gann": gann, "lunar": lunar, "gzone": gzone}


if __name__ == "__main__":
    syms = tuple(sys.argv[1:]) or SYMBOLS
    res = run(syms, stride=int(os.environ.get("LAB_STRIDE", "4")))
    OUT_JSON.parent.mkdir(exist_ok=True)
    OUT_JSON.write_text(json.dumps(res, indent=1))
    OUT_MD.write_text(report(res["rows"], res["conflicts"], res["confluence"], res["meta"], res.get("gann"), res.get("lunar"), res.get("gzone"), res.get("by_symbol")))
    print(OUT_MD.read_text()[:3000])
