"""BPR (Balanced Price Range) detector - modules/bpr.py - on hand-made candles. Mock data only.
Run: PYTHONPATH=. python3 tests/test_bpr.py"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import bpr as B  # noqa: E402

PAD = [(100, 100.5, 99.5, 100)] * 15   # calm start so the ATR exists (~1.0)


def cols(rows):
    return [[r[k] for r in rows] for k in range(4)]


def mirror(rows):   # price x -> 200 - x: a bullish picture becomes the bearish one
    return [(200 - o, 200 - l_, 200 - h, 200 - c) for o, h, l_, c in rows]


BULL = PAD + [(100, 101, 99, 100), (100, 100.5, 95, 96), (96, 97, 94, 95),   # bearish FVG at 17: zone 97..99
              (95, 96, 94, 95), (95, 99.5, 95, 99), (99, 103, 98.5, 102),    # bullish FVG at 20: zone 96..98.5 -> overlap 97..98.5
              (102, 104, 101, 103), (103, 103.5, 98, 99)]   # 21: extreme 104; 22: wick to 98 = the test
z = B.find(*cols(BULL))
assert len(z) == 1, z
z = z[0]
assert z["side"] == 1 and z["i1"] == 17 and z["i2"] == 20 and (z["lo"], z["hi"]) == (97.0, 98.5) and z["state"] == "tested" and z["t"] == 22, z
p = z["plan"]
a20 = B.atr_series(*cols(BULL)[1:])[20]
assert p["entry"] == 98.5 and abs(p["stop"] - (97 - B.STOP_ATR * a20)) < 1e-9, p
r = 98.5 - p["stop"]
assert abs(p["tps"][0] - (98.5 + 2 * r)) < 1e-9, p
assert p["tps"][1] == (104.0 if 104.0 > p["tps"][0] else 98.5 + 3 * r), p   # TP2 = the high after formation (104) when it is beyond TP1

# the mirror: bullish FVG then bearish FVG = bearish BPR, same geometry
zb = B.find(*cols(mirror(BULL)))
assert len(zb) == 1 and zb[0]["side"] == -1 and (zb[0]["lo"], zb[0]["hi"]) == (101.5, 103.0) and zb[0]["t"] == 22, zb
assert zb[0]["plan"]["entry"] == 101.5 and zb[0]["plan"]["stop"] > 103.0 and zb[0]["plan"]["tps"][0] < 101.5

# gaps that do not overlap -> no BPR
NO = PAD + [(100, 101, 99, 100), (100, 100.5, 95, 96), (96, 97, 94, 95), (95, 96, 94, 95), (95, 96.4, 93, 96), (96, 99, 96.5, 98.5)]
assert all(not (x["lo"] < x["hi"]) for x in B.find(*cols(NO))) and B.find(*cols(NO)) == []

# too far apart (> MAX_GAP bars between the two gaps) -> no BPR
FAR = BULL[:18] + [(95, 95.5, 94.5, 95)] * (B.MAX_GAP + 2) + BULL[18:]
assert B.find(*cols(FAR)) == []

# a later close below the far edge = broken (the test is still the trade)
BRK = BULL + [(99, 99.2, 96, 96.5)]
zz = B.find(*cols(BRK))[0]
assert zz["state"] == "broken" and zz["t"] == 22 and zz["b"] == 23 and zz["plan"]

# the test candle closes through the zone: still a trade (no hindsight filter), then broken on the same bar
THRU = BULL[:22] + [(103, 103.5, 95, 95.5)]
zt = B.find(*cols(THRU))[0]
assert zt["t"] == 22 and zt["plan"] and zt["state"] == "broken" and zt["b"] == 22, zt

# backtest through the signal ledger: the tested BPR is replayed (stop hit on 24 in BRK? price went to 96 < stop -> loss)
H = 3_600_000
df = pd.DataFrame(BRK + [(96.5, 97, 96, 96.5)] * 200, columns=["open", "high", "low", "close"])
df.insert(0, "time", pd.to_datetime([1_700_000_000_000 + i * H for i in range(len(df))], unit="ms"))
bt = B.backtest(df, "1h")
bull = [x for x in bt["rows"] if x["sub"] == "bull"]   # the later candles form real bearish BPRs too (found and replayed as well)
assert len(bull) == 1 and bull[0]["src"] == "bpr" and bull[0]["entry"] == 98.5 and bull[0]["review"]["outcome"] == "sl", bull
assert bull[0]["review"]["mfe_r"] == 0.0   # the fill candle's own high is not counted as a move our way (order inside a candle is unknown)
assert bt["stats"]["n"] == bt["n"] >= 1 and bt["stats"]["level"] == "collecting" and bt["advice_ar"]
print("ok bpr")
