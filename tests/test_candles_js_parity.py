"""Candlestick patterns: modules/candles.py and the chart JS cdlScan give the same ids on the same bars. Needs node."""
import json, os, subprocess, sys
import numpy as np
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import candles  # noqa: E402

src = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
block = src[src.index("const CDL = "):src.index("/* Volume profile")]
js = (block + "\nconst cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
      "console.log(JSON.stringify(cases.map(r => cdlScan(r.map(b => ({o:b[0], h:b[1], l:b[2], c:b[3]})), 300))));")
rng = np.random.default_rng(5)
cases = []
for _ in range(120):
    n = 200
    c = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, n)))
    o = np.r_[c[0], c[:-1]] * (1 + rng.normal(0, 0.002, n))
    if rng.random() < .3:
        o = np.r_[c[0], c[:-1]]                        # no gaps (crypto-like)
    h = np.maximum(o, c) * (1 + np.abs(rng.normal(0, 0.004, n)) * rng.choice([0, 1, 3], n))
    l = np.minimum(o, c) * (1 - np.abs(rng.normal(0, 0.004, n)) * rng.choice([0, 1, 3], n))
    dj = rng.random(n) < .05
    c = np.where(dj, o, c)                             # some exact dojis
    cases.append(np.c_[o, h, l, c].round(6).tolist())
out = subprocess.run(["node", "-e", js], input=json.dumps(cases), capture_output=True, text=True, timeout=120)
assert out.returncode == 0, out.stderr
jsr = json.loads(out.stdout)
seen = {}
for i, (cs, jr) in enumerate(zip(cases, jsr)):
    df = pd.DataFrame(cs, columns=["open", "high", "low", "close"])
    pr = [[a, b] for a, b in candles.scan(df, 300)]
    assert pr == jr, (i, [x for x in pr if x not in jr][:3], [x for x in jr if x not in pr][:3])
    for _, ids in pr:
        for k in ids:
            seen[k] = seen.get(k, 0) + 1
missing = set(candles.CANDLES) - set(seen)
assert len(missing) <= 4, ("never seen on random bars", missing)
print("test_candles_js_parity: OK", len(cases), "cases,", len(seen), "kinds; not seen:", sorted(missing))
