"""Lab detectors for the schools added 2026-12 (owner approved the lab run 2026-12-05): REMAINING_SCHOOLS row 7.

Rules written BEFORE any result. Each one only names a direction; the lab trades it with its usual fixed rule
(entry = close, stop = 1.5 ATR, target = 1.5 R) so every school is compared the same way.

- cp_<pattern>  (modules/patterns.find, incl. diamond / island / bump-and-run): the textbook bias, only on the step where
  the pattern FIRST appears (it stays on the chart for many bars; counting every bar would repeat the same trade).
  Patterns without a bias (horizontal channel, symmetrical triangle, megaphone) are skipped.
- sc_elliott / sc_gann / sc_candles  (modules/school_calls, the brain's daily calls): the call's side, on any timeframe.
  The harmonic call is already in the lab (harm_* keys); the patterns call is the cp_* keys above.
- ews_<shape>  (modules/elliott_shapes.classify_tail on the volatility-scaled zig-zag): a shape that ends on the newest
  pivot (<= 8 bars old), once per pivot. Every shape ends a move, so the trade is AGAINST the last leg (a correction
  ends -> the trend resumes; an impulse / diagonal ends -> a correction starts).
"""
from __future__ import annotations

from modules import patterns, school_calls
from modules.elliott_shapes import classify_tail
from modules.harmonic import vol_dev, zigzag
from modules.signals import BEAR, BULL

EWS_AGE = 8
SC_KEYS = ("elliott", "gann", "candles")
SCHOOLS = {**{k: "Chart patterns" for k in patterns.PATTERNS},
           "sc_elliott": "School call: Elliott", "sc_gann": "School call: Gann", "sc_candles": "School call: Candles"}
SHAPES = ("zigzag", "regular_flat", "expanded_flat", "running_flat", "impulse", "ending_diagonal", "leading_diagonal",
          "contracting", "expanding", "double_zigzag", "double_three", "double_combo", "triple_zigzag", "triple_three", "triple_combo")
SCHOOLS.update({f"ews_{s}": "Elliott shapes" for s in SHAPES})


def _sig(key, fam, d):
    return {"key": key, "family": fam, "direction": BULL if d > 0 else BEAR}


def new_signals(win, state):
    """Signal dicts for one walk window. `state` (a dict kept across the walk of one market) remembers what was seen
    at the previous step so a pattern / shape counts once."""
    out = []
    try:
        found = patterns.find(win)
    except Exception:
        found = {}
    seen = state.get("cp", set())
    for pid in found:
        bias = patterns.PATTERNS.get(pid, (None, None))[1]
        if bias and pid not in seen:
            out.append(_sig(pid, "Chart patterns", 1 if bias == "buy" else -1))
    state["cp"] = set(found)
    rows = [{"h": h, "l": l, "c": c, "o": o} for h, l, c, o in
            zip(win["high"].values, win["low"].values, win["close"].values, win["open"].values if "open" in win else win["close"].values)]
    for k in SC_KEYS:
        try:
            q = school_calls.CALLS[k](rows)
        except Exception:
            q = None
        if q:
            out.append(_sig(f"sc_{k}", "School calls", 1 if q["side"] == "long" else -1))
    try:
        zz = zigzag(win["high"].values, win["low"].values, vol_dev(win, 2.5, 0.001, 0.025))
    except Exception:
        zz = []
    piv = win["time"].iloc[zz[-1][0]] if zz else None   # pivot time, not its window index (the window slides)
    if len(zz) >= 4 and len(win) - 1 - zz[-1][0] <= EWS_AGE and piv != state.get("ews"):
        name = classify_tail([p for _, p, _ in zz[-12:]])
        if name:
            state["ews"] = piv
            out.append(_sig(f"ews_{name}", "Elliott shapes", -1 if zz[-1][1] > zz[-2][1] else 1))
    return out
