"""Per-school daily calls (Elliott golden zone, Harmonic, Gann 1x1): synthetic candles, no network."""
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import school_calls as sc, daily_forecast as df_


def path_rows(path, per=12, wick=0.001):
    out = []
    for k in range(len(path) - 1):
        for j in range(per):
            v = path[k] + (path[k + 1] - path[k]) * j / per
            out.append({"h": v * (1 + wick), "l": v * (1 - wick), "c": v})
    v = path[-1]
    out.append({"h": v * (1 + wick), "l": v * (1 - wick), "c": v})
    return out


# Elliott: leg 100 -> 150, then back to 119 (0.62 of the leg) -> long, stop under 100
rows = path_rows([130, 100, 150, 119], per=14)
c = sc.elliott_call(rows)
assert c and c["side"] == "long" and c["stop"] < 100 < c["entry"] < c["target"], c
assert sc.elliott_call(path_rows([130, 100, 150, 140], per=14)) is None        # only 0.2 back: not the golden zone
assert sc.elliott_call(path_rows([130, 100, 150, 95, 99], per=14)) is None     # passed the leg start
s = sc.elliott_call(path_rows([120, 150, 100, 131], per=14))                    # mirror: short
assert s and s["side"] == "short" and s["stop"] > 150, s

# Harmonic: Three Drives that completed at D3 two bars ago
td = path_rows([140, 150, 120, 141, 111.6, 132.18, 103.37], per=12) + [{"h": 104.5 + k * .3, "l": 103.6 + k * .3, "c": 104.2 + k * .3} for k in range(4)]
h = sc.harmonic_call(td, max_age=40)
assert h and h["side"] == "long" and h["stop"] < 103.37 and "ThreeDrives" in h["why"], h

# Gann: fall to a low, drift below the 1x1, then a sharp close back above it in the last bar -> long, stop = the low
g_rows = path_rows([130, 100], per=20)
lo_i = len(g_rows) - 1
for k in range(12):
    g_rows.append({"h": 100.4, "l": 99.9, "c": 100.2})          # flat: the 1x1 rises above price
g_rows.append({"h": 112, "l": 100.2, "c": 111.5})               # strong close back above the 1x1
g = sc.gann_call(g_rows)
assert g and g["side"] == "long" and abs(g["stop"] - 100 * 0.999) < 0.5, g

# every call: 1.5 R, and calls() never raises
for x in (c, s, h, g):
    assert abs(abs(x["target"] - x["entry"]) / abs(x["entry"] - x["stop"]) - 1.5) < 1e-9
assert set(sc.calls(rows)) == set(sc.SCHOOLS)

# daily_forecast.record_schools writes one record per school with a setup, id symbol|day|school, scored on its own
tmp = Path(tempfile.mkdtemp())
long_rows = path_rows([130, 100, 150, 119], per=25)
assert sc.elliott_call(long_rows)
written = df_.record_schools(lambda s_, tf, n: long_rows, today="2026-12-03", folder=tmp)
assert written and all(w["id"].endswith("|elliott") or w["id"].endswith("|harmonic") or w["id"].endswith("|gann") or w["id"].endswith("|patterns") for w in written)
assert all(w["school"] in sc.SCHOOLS and "why" in w for w in written)
later = [{"day": f"2026-12-{d:02d}", "h": 200, "l": 118, "c": 199} for d in range(4, 4 + df_.HORIZON)]
new = df_.score_due(lambda s_, tf, n: later, today="2026-12-31", folder=tmp)
assert new and all(r["school"] in sc.SCHOOLS for r in new), new[:2]
txt = df_.write_summary(folder=tmp, out=tmp / "S.md")
assert "elliott ·" in txt, txt
print("test_school_calls: OK", len(written), "school calls")

# chart patterns school: a pattern with a textbook bias -> a call on that side, stop past the pattern's extreme
import numpy as np  # noqa: E402
rng = np.random.default_rng(11)
hits = 0
for _ in range(120):
    n = 160
    t = np.arange(n)
    cl = 100 * np.exp(np.cumsum(rng.normal(rng.choice([-1, 0, 1]) * 0.002, 0.006, n)) + 0.03 * np.sin(t / rng.uniform(5, 14)) * (1 - t / n * rng.uniform(0, .9)))
    r_ = [{"h": float(x * 1.003), "l": float(x * 0.997), "c": float(x)} for x in cl]
    pc = sc.pattern_call(r_)
    if pc:
        hits += 1
        assert (pc["side"] == "long" and pc["stop"] < pc["entry"]) or (pc["side"] == "short" and pc["stop"] > pc["entry"]), pc
assert hits >= 3, hits
assert "patterns" in sc.calls(rows)
print("test_school_calls patterns: OK", hits, "calls")

# candles school: a hammer at the 20-bar low after a fall -> long, stop under the hammer's low
from modules import candles  # noqa: E402
fall = [{"o": 120 - k + 0.5, "h": 120 - k + 0.8, "l": 120 - k - 0.8, "c": 120 - k - 0.5} for k in range(30)]
fall.append({"o": 90.2, "h": 91.0, "l": 87.0, "c": 90.9})          # long lower wick, small body near the top
assert "hammer" in candles.at([r["o"] for r in fall], [r["h"] for r in fall], [r["l"] for r in fall], [r["c"] for r in fall], len(fall) - 1)
cc = sc.candle_call(fall)
assert cc and cc["side"] == "long" and cc["stop"] < 87.0 and "Hammer" in cc["why"], cc
assert sc.candle_call([{k: v for k, v in r.items() if k != "o"} for r in fall]) is None    # no open price: no call
print("test_school_calls candles: OK")
