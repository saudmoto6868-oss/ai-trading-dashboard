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
# hand-built bars for each round-2 shape (gaps are rare on random bars)
def base(up):
    out=[]; p=100.0
    for k in range(12):
        p = p + (0.5 if up else -0.5)
        o = p - 0.25 if up else p + 0.25
        out.append([o, max(o,p)+0.5, min(o,p)-0.5, p])
    return out
D = {  # o h l c
 "three_inside_up": (0, [[99,99.2,95.8,96],[96.5,97.6,96.3,97.5],[97.5,99.6,97.4,99.5]]),
 "three_inside_down": (1, [[101,104.2,100.8,104],[103.5,103.7,102.4,102.5],[102.5,102.6,100.4,100.5]]),
 "three_outside_up": (0, [[95,95.2,93.8,94],[93.8,96.6,93.7,96.5],[96.5,97.6,96.4,97.5]]),
 "three_outside_down": (1, [[106,107.2,105.8,107],[107.2,107.3,104.4,104.5],[104.5,104.6,103.4,103.5]]),
 "abandoned_baby_bull": (0, [[96,96.1,93.9,94],[93,93.3,92.7,93.01],[94,96.1,93.9,96]]),
 "abandoned_baby_bear": (1, [[104,106.1,103.9,106],[107,107.3,106.7,107.01],[106,106.1,103.9,104]]),
 "kicker_bull": (0, [[96,96.1,93.9,94],[96.5,98.6,96.4,98.5]]),
 "kicker_bear": (1, [[104,106.1,103.9,106],[103.5,103.6,101.4,101.5]]),
 "belt_hold_bull": (0, [[93,95.6,93,95.5]]),
 "belt_hold_bear": (1, [[107,107,104.4,104.5]]),
 "tasuki_up": (1, [[106,106.6,105.9,106.5],[107,108.1,106.9,108],[107.5,107.6,106.7,106.8]]),
 "tasuki_down": (0, [[94,94.1,93.4,93.5],[93,93.1,91.9,92],[92.5,93.3,92.4,93.2]]),
 "rising_three": (1, [[106,108.1,105.9,108],[107.8,107.9,107.3,107.4],[107.4,107.5,106.9,107],[107,107.1,106.5,106.6],[106.6,108.7,106.5,108.6]]),
 "falling_three": (0, [[94,94.1,91.9,92],[92.2,92.7,92.1,92.6],[92.6,93.1,92.5,93],[93,93.5,92.9,93.4],[93.4,93.5,91.3,91.4]]),
 "on_neck": (0, [[96,96.1,93.9,94],[93,93.95,92.9,93.9]]),
 "in_neck": (0, [[96,96.1,93.9,94],[93.5,94.15,93.4,94.1]]),
}
designed = {}
for name, (up, bars) in D.items():
    rows = base(up) + bars
    designed[name] = len(cases)
    cases.append([[r[0], r[1], r[2], r[3]] for r in rows])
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
for name, ci in designed.items():
    last = len(cases[ci]) - 1
    assert any(a == last and name in ids for a, ids in jsr[ci]), (name, jsr[ci])
    seen[name] = seen.get(name, 0) + 1
missing = set(candles.CANDLES) - set(seen)
assert len(missing) <= 4, ("never seen on random bars", missing)
print("test_candles_js_parity: OK", len(cases), "cases,", len(seen), "kinds; not seen:", sorted(missing))
