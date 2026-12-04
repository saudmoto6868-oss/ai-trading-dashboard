"""The brain knows the daily school calls (Elliott / Harmonic / Gann / chart patterns / candles): they move the Top-7 score,
are sent as their own list, and are logged + graded per school. Run: PYTHONPATH=. python3 tests/test_brain_schools.py"""
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd

from modules import brain as B
from modules import daily_top as T
from modules import school_calls as SC

calls = {"S": {"elliott": {"side": "long", "entry": 100.0, "stop": 95.0, "target": 107.5, "why": "golden zone"},
               "candles": {"side": "short", "entry": 100.0, "stop": 102.0, "target": 97.0, "why": "shooting star"}}}
base = {"symbol": "S", "direction": "bullish", "stars": 3, "schools": ["A"], "rr1": 2.0, "confluence": {"n": 3, "of": 5, "agree": ["1d", "4h", "1h"]}}
p0, _ = T.score_plan(base)
p1, why = T.score_plan(base, calls=calls)
assert p1 == p0 + 1 - 1, (p0, p1)                       # elliott agrees (+1), candles against (-1)
assert any("agree: elliott" in w for w in why) and any("AGAINST: candles" in w for w in why), why
p2, _ = T.score_plan(dict(base, direction="bearish"), calls=calls)
assert p2 == T.score_plan(dict(base, direction="bearish"))[0] + 1 - 1
assert T.score_plan(dict(base, symbol="other"), calls=calls)[0] == p0   # other symbols untouched
top = T.rank([base, dict(base, symbol="Z")], calls={"Z": {"gann": {"side": "long", "entry": 1, "stop": 0.5, "target": 1.75, "why": "1x1"}}})
assert top[0]["symbol"] == "Z", top                     # the agreeing school call lifts Z above S

items = T.school_items(calls)
assert {i["schools"][0] for i in items} == {"elliott", "candles"} and all(i["tps"] and i["exit"]["targets"] for i in items)
txt = T.format_schools(calls)
assert "إليوت" in txt and "الشموع اليابانية" in txt and "مش دليل" in txt, txt
assert "No school" in T.format_schools({}, ar=False)

# logged and graded per school (the elliott long hits its 1.5R target, the candles short is stopped)
with tempfile.TemporaryDirectory() as d:
    log = Path(d) / "log.jsonl"
    now = time.time() - 2 * 86400
    B.record(items, now, path=log)
    ents = B.load(log)
    assert len(ents) == 2
    df = pd.DataFrame({"time": pd.to_datetime([now + 3600 * k for k in range(1, 6)], unit="s"), "high": [101, 103, 108, 108, 108], "low": [99, 99.5, 100, 100, 100], "close": [100, 102, 107, 107, 107]})
    g = {}
    assert B.grade(ents, g, lambda s, tf: df, time.time()) == 2
    st = B.stats(ents, g)["school"]
    assert st["elliott"]["avg_r"] == 1.5 and st["candles"]["avg_r"] == -1.0 and not st["elliott"]["evidence"], st

# real school_calls on synthetic daily candles: runs for every school without crashing
rng = np.random.default_rng(3)
c = 100 + np.cumsum(rng.normal(0, 1.5, 300))
df = pd.DataFrame({"time": pd.date_range("2026-01-01", periods=300, freq="D"), "open": c + rng.normal(0, .3, 300), "high": c + 1.2, "low": c - 1.2, "close": c})
got = T.school_calls_for(lambda s, tf: df, ["X", "Y"])
for sym, sch in got.items():
    assert set(sch) <= set(SC.SCHOOLS) and all(v["side"] in ("long", "short") for v in sch.values())
assert T.school_calls_for(lambda s, tf: None, ["X"]) == {}

# Regression: changing an in-progress daily candle must not change school calls.
closed_times = pd.date_range("2026-10-06", periods=60, freq="D")
rng2 = np.random.default_rng(77)
base_close = 150 + np.cumsum(rng2.normal(0, 1.0, 60))
closed_df = pd.DataFrame({
    "time": closed_times,
    "open": base_close - 0.2,
    "high": base_close + 1.0,
    "low": base_close - 1.0,
    "close": base_close,
})
forming = pd.DataFrame([{
    "time": pd.Timestamp("2026-12-04T00:00:00Z"),
    "open": 150.0, "high": 151.0, "low": 149.0, "close": 150.0,
}])
live_a = pd.concat([closed_df, forming], ignore_index=True)
live_b = live_a.copy()
live_b.loc[live_b.index[-1], ["open", "high", "low", "close"]] = [150.0, 180.0, 120.0, 175.0]
fixed_now = pd.Timestamp("2026-12-04T12:00:00Z")
calls_a = T.school_calls_for(lambda s, tf: live_a, ["X"], now_utc=fixed_now)
calls_b = T.school_calls_for(lambda s, tf: live_b, ["X"], now_utc=fixed_now)
assert calls_a == calls_b, (calls_a, calls_b)

# Missing candle-open timestamps fail closed instead of trusting an unknown last bar.
no_time = live_a.drop(columns=["time"])
assert T.school_calls_for(lambda s, tf: no_time, ["X"], now_utc=fixed_now) == {}
print("ok brain schools", {k: sorted(v) for k, v in got.items()})
