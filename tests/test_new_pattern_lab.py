"""modules/new_pattern_lab: a chart pattern counts once (first appearance), its bias sets the side; every new key has a school."""
import os, sys
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules import new_pattern_lab as N, strategy_lab as L  # noqa: E402
from modules.signals import BEAR  # noqa: E402


def shape(path, per):
    xs = []
    for k in range(len(path) - 1):
        xs += [path[k] + (path[k + 1] - path[k]) * j / per[k] for j in range(per[k])]
    xs.append(path[-1]); c = np.array(xs); o = np.r_[c[0], c[:-1]]
    return pd.DataFrame({"time": pd.date_range("2025-01-01", periods=len(c), freq="h"), "open": o,
                         "high": np.maximum(o, c) + .3, "low": np.minimum(o, c) - .3, "close": c})


df = shape([100, 103, 115, 104], [30, 15, 25])
st = {}
s1 = [s for s in N.new_signals(df, st) if s["key"] == "cp_bump_top"]
assert len(s1) == 1 and s1[0]["direction"] == BEAR, s1
s2 = [s for s in N.new_signals(df, st) if s["key"] == "cp_bump_top"]
assert s2 == [], "same pattern on the next step must not count again"
for k in N.SCHOOLS:
    assert L.SCHOOL.get(k) == N.SCHOOLS[k], k
assert {"cp_bump_top", "cp_island_bottom", "sc_elliott", "ews_impulse"} <= set(L.SCHOOL)
print("test_new_pattern_lab: OK")
