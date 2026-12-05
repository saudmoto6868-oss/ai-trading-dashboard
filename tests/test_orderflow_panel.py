"""orderflow_panel.build_panel (from GitLab main 73f84798): descriptive only, synthetic candles + prints.
Run: PYTHONPATH=. python3 tests/test_orderflow_panel.py"""
import numpy as np
import pandas as pd

from modules.orderflow_panel import build_panel

r = np.random.default_rng(1)
c = 100 + np.cumsum(r.normal(0, 1, 300) + (r.random(300) < 0.08) * r.choice([-1, 1], 300) * 4)
o = np.r_[c[0], c[:-1]]
df = pd.DataFrame({"open": o, "high": np.maximum(o, c) + .5, "low": np.minimum(o, c) - .5, "close": c, "volume": r.uniform(1, 10, 300)})
t = pd.DataFrame({"ts": np.arange(400) * 2.0, "price": np.round(c[-1] + r.normal(0, .05, 400), 2), "size": r.uniform(.1, 2, 400),
                  "side": r.choice(["buy", "sell"], 400)})
p = build_panel(df, trades=t, tick=0.01)
assert p["zones"] and p["volume_profile"] and p["volume_profile"]["poc"] is not None, p
assert p["note"].startswith("descriptive"), p["note"]
for bad in ("entry", "stop", "size", "order"):
    assert not any(bad in k for k in p), (bad, list(p))
try:
    build_panel(df.iloc[0:0])
    raise AssertionError("empty candles must fail")
except ValueError:
    pass
print("ok orderflow panel:", len(p["zones"]), "zones, POC", p["volume_profile"]["poc"], "up", p["nearest_up"], "down", p["nearest_down"])
