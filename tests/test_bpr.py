"""BPR (Balanced Price Range) as a full method - modules/bpr.py - on hand-made candles. Mock data only.
Run: PYTHONPATH=. python3 tests/test_bpr.py"""
import os
import random
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import bpr as B  # noqa: E402

PAD = [(100, 100.5, 99.5, 100)] * 15   # calm start so the ATR exists


def cols(rows):
    return [[r[k] for r in rows] for k in range(4)]


def mirror(rows):   # price x -> 200 - x: a bullish picture becomes the bearish one
    return [(200 - o, 200 - l_, 200 - h, 200 - c) for o, h, l_, c in rows]


def frame(rows, step=3_600_000):
    df = pd.DataFrame(rows, columns=["open", "high", "low", "close"])
    df.insert(0, "time", pd.to_datetime([1_700_000_000_000 + i * step for i in range(len(df))], unit="ms"))
    return df


BULL = PAD + [(100, 101, 99, 100), (100, 100.5, 95, 96), (96, 97, 94, 95),   # bearish FVG at 17: zone 97..99
              (95, 96, 94, 95), (95, 99.5, 95, 99), (99, 103, 98.5, 102),    # bullish FVG at 20: zone 96..98.5 -> overlap 97..98.5
              (102, 104, 101, 103), (103, 103.5, 98, 99)]                     # 22: wick to 98 = the test
o, h, l_, c = cols(BULL)
z = B.find(o, h, l_, c)
assert len(z) == 1, z
z = z[0]
assert z["kind"] == "fvg" and z["side"] == 1 and z["i1"] == 17 and z["i2"] == 20 and (z["lo"], z["hi"]) == (97.0, 98.5), z
assert z["state"] == "tested" and z["t"] == 22, z
# plan (fixed at formation): entry top, stop under the zone, TP1 2R, TP2 = the highest high of the 50 bars before i2 (101) if beyond TP1, else 3R
p = z["plan"]
a20 = B.atr_series(h, l_, c)[20]
r = 98.5 - (97 - B.STOP_ATR * a20)
assert p["entry"] == 98.5 and abs(p["stop"] - (97 - B.STOP_ATR * a20)) < 1e-9 and abs(p["tps"][0] - (98.5 + 2 * r)) < 1e-9, p
assert p["tps"][1] == (101.0 if 101.0 > p["tps"][0] else 98.5 + 3 * r), p
ce = B.plan_at_formation(z, h, l_, c, mode="ce")
assert ce["entry"] == 97.75 and ce["stop"] == p["stop"] and ce["mode"] == "ce"

# the mirror: bearish BPR with the same geometry
zb = B.find(*cols(mirror(BULL)))
assert len(zb) == 1 and zb[0]["side"] == -1 and (zb[0]["lo"], zb[0]["hi"]) == (101.5, 103.0) and zb[0]["t"] == 22, zb
assert zb[0]["plan"]["entry"] == 101.5 and zb[0]["plan"]["stop"] > 103.0 and zb[0]["plan"]["tps"][0] < 101.5

# gaps that do not overlap / too far apart -> nothing
NO = PAD + [(100, 101, 99, 100), (100, 100.5, 95, 96), (96, 97, 94, 95), (95, 96, 94, 95), (95, 96.4, 93, 96), (96, 99, 96.5, 98.5)]
assert B.find(*cols(NO)) == []
FAR = BULL[:18] + [(95, 95.5, 94.5, 95)] * (B.MAX_GAP + 2) + BULL[18:]
assert B.find(*cols(FAR)) == []

# a later close below the far edge = broken (the test is still the trade); a test candle closing through = trade + broken on that bar
zz = B.find(*cols(BULL + [(99, 99.2, 96, 96.5)]))[0]
assert zz["state"] == "broken" and zz["t"] == 22 and zz["b"] == 23 and zz["plan"]
zt = B.find(*cols(BULL[:22] + [(103, 103.5, 95, 95.5)]))[0]
assert zt["t"] == 22 and zt["plan"] and zt["state"] == "broken" and zt["b"] == 22, zt

# ---- dimensions (bars <= i2 only)
f = B.features(z, o, h, l_, c)
assert f["why_en"] == ["swept sell-side liquidity first", "displacement candle", "in discount", "solid zone size"], f
assert f["points"] == 5 and f["grade"] == "A" and "سحب سيولة" in f["why_ar"][0]
up = {"bias": 1, "zones": []}
dn = {"bias": -1, "zones": []}
inz = {"bias": 1, "zones": [{"side": 1, "lo": 96.0, "hi": 99.0, "what": "fvg"}]}
assert B.features(z, o, h, l_, c, htf=up)["grade"] == "A+" and B.features(z, o, h, l_, c, htf=up)["points"] == 7
assert B.features(z, o, h, l_, c, htf=dn)["points"] == 3 and "ضد اتجاه الفريم الأكبر" in B.features(z, o, h, l_, c, htf=dn)["why_ar"]
assert B.features(z, o, h, l_, c, htf=inz)["points"] == 9
assert B.features(z, o, h, l_, c, htf={"bias": 1, "zones": [{"side": -1, "lo": 96.0, "hi": 99.0}]})["points"] == 7   # an opposite-side HTF zone does not count
# a grade never looks at bars after i2: changing the future leaves it unchanged
f2 = B.features(z, *cols(BULL[:21] + [(103, 120, 60, 70)] * 5))
assert f2 == f

# ---- higher timeframe context
rise = [(100 + i, 101 + i, 99.5 + i, 100.8 + i) for i in range(80)]
fall = [(200 - i, 200.5 - i, 199 - i, 199.2 - i) for i in range(80)]
assert B.htf_context(*cols(rise))["bias"] == 1 and B.htf_context(*cols(fall))["bias"] == -1
assert B.htf_context(*cols(rise[:30])) == {"bias": 0, "zones": []}
assert all(zx["side"] in (1, -1) and zx["lo"] < zx["hi"] for zx in B.htf_context(*cols(rise))["zones"])
assert B.HTF_OF["15m"] == "4h" and B.HTF_OF["5m"] == "1h" and B.HTF_OF["1h"] == "4h"

# ---- READY trades: a fresh zone with price near its entry, graded; far from price = not ready
near = PAD + BULL[:22] + [(103, 103.2, 99.8, 100)]   # fresh (low 99.8 > 98.5), last close 100 near the 98.5 entry (ready() needs >= 30 bars)
R = B.ready(frame(near), "1h")
assert len(R) == 1 and R[0]["kind"] == "fvg" and R[0]["side"] == 1 and R[0]["plan"]["entry"] == 98.5 and R[0]["grade"] == "A" and R[0]["htf"] == "4h", R
assert R[0]["dist_atr"] <= B.NEAR_ATR and R[0]["why_ar"]
assert B.ready(frame(PAD + BULL[:22]), "1h") == []   # last close 103: too far from the entry
assert B.ready(frame(near), "1h", htf_df=frame(fall))[0]["grade"] == "B"   # the higher timeframe falls: graded down
assert B.ready(frame(near), "1h", htf_df=frame(fall), min_grade="A") == []
assert B.ready(frame(near), "1h", mode="ce")[0]["plan"]["entry"] == 97.75

# ---- IFVG kind: two inverted gaps facing each other, checked on random candles against the leg list itself
rnd = random.Random(7)
rows, px = [], 100.0
for _ in range(600):
    o_ = px
    px = max(1.0, o_ + rnd.gauss(0, 1.2) + (rnd.random() < 0.08) * rnd.choice([-1, 1]) * rnd.uniform(2, 5))
    rows.append((o_, max(o_, px) + abs(rnd.gauss(0, .6)), min(o_, px) - abs(rnd.gauss(0, .6)), px))
O, H, L, C = cols(rows)
legs = B.ifvgs(B.fvgs(H, L, B.atr_series(H, L, C)), C)
ZI = B.find(O, H, L, C, kind="ifvg")
assert ZI, "random candles should produce IFVG-BPRs"
for zi in ZI:
    a = [g for g in legs if g["i"] == zi["i1"]]
    b = [g for g in legs if g["i"] == zi["i2"]]
    assert a and b and zi["kind"] == "ifvg" and zi["lo"] < zi["hi"]
    assert any(g1["side"] != g2["side"] and g2["side"] == zi["side"] and max(g1["lo"], g2["lo"]) == zi["lo"] and min(g1["hi"], g2["hi"]) == zi["hi"] for g1 in a for g2 in b)
for g in legs:   # every IFVG really was closed through after its gap, and its role flipped
    src = [x for x in B.fvgs(H, L, B.atr_series(H, L, C)) if x["i"] == g["src"]][0]
    assert g["side"] == -src["side"] and g["i"] > src["i"] and ((C[g["i"]] < src["lo"]) if src["side"] > 0 else (C[g["i"]] > src["hi"]))

# ---- backtest through the ledger, split by grade
bt = B.backtest(frame(rows), "1h")
assert bt["n"] > 10 and set(bt["by_grade"]) <= {"A+", "A", "B", "C"} and sum(v["signals"] for v in bt["by_grade"].values()) == bt["n"]
assert all(rw["src"] == "bpr" and rw["sub"].split()[1] in ("fvg", "ifvg") for rw in bt["rows"]) and bt["advice_ar"]
print("ok bpr")
