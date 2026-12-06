"""The chart port (modules/ws/21j_pic_ma.js picMaFind) gives exactly what modules.pic_ma.find gives: same hits, order,
state, bars and prices, on random-walk candles plus the hand cases of tests/test_pic_ma.py (and their mirrors). Runs node.
Run: PYTHONPATH=. python3 tests/test_pic_ma_js_parity.py"""
import json
import os
import random
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests"))
from modules import pic_ma as P  # noqa: E402
from test_pic_ma import CASES, mirror  # noqa: E402

math_js = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
helpers = math_js[math_js.index("const CP_W"):math_js.index("/* Volume profile")]   # cpAtr / cpFractal, as the chart has them
pic_js = open(os.path.join(ROOT, "modules", "ws", "21i_pic_patterns.js"), encoding="utf8").read()
core = pic_js[pic_js.index("/* PIC-BEGIN"):pic_js.index("/* PIC-END */")]
ma_js = open(os.path.join(ROOT, "modules", "ws", "21j_pic_ma.js"), encoding="utf8").read()
ma = ma_js[ma_js.index("/* PIC-MA-BEGIN"):ma_js.index("/* PIC-MA-END */")]   # 21i loads before 21j: picEma / picInvert / picHit come from it
js = (helpers + "\n" + core + "\n" + ma + "\nconst cases = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n"
      "console.log(JSON.stringify(cases.map(r => picMaFind(r.map(b => ({o:b[0], h:b[1], l:b[2], c:b[3]}))))));")


def walk(seed):   # random walk with an occasional jump; some series trend, some range
    rnd = random.Random(seed)
    n, c, out = rnd.choice([60, 120, 200, 300]), 100.0, []
    drift, vol = rnd.choice([-0.15, 0, 0, 0.15]), rnd.choice([0.4, 0.8, 1.2])
    for _ in range(n):
        o = c
        c = max(1.0, o + drift + rnd.gauss(0, vol) + (rnd.random() < 0.06) * rnd.choice([-1, 1]) * rnd.uniform(2, 5) - 0.02 * (o - 100) * (drift == 0))
        out.append([round(o, 4), round(max(o, c) + abs(rnd.gauss(0, vol / 2)), 4), round(min(o, c) - abs(rnd.gauss(0, vol / 2)), 4), round(c, 4)])
    return out


N_WALK = 600
cases = [walk(s) for s in range(N_WALK)]
for d, _, _ in CASES.values():
    for x in (d, mirror(d)):
        cases.append([[b["o"], b["h"], b["l"], b["c"]] for b in x])

out = subprocess.run(["node", "-e", js], input=json.dumps(cases), capture_output=True, text=True, timeout=180)
assert out.returncode == 0, out.stderr[-2000:]
jsr = json.loads(out.stdout)
assert len(jsr) == len(cases)
found, found_walk, hits = {}, {}, 0
for k, (rows, jr) in enumerate(zip(cases, jsr)):
    pr = P.find([{"o": r[0], "h": r[1], "l": r[2], "c": r[3]} for r in rows])
    assert [h["id"] for h in pr] == [h["id"] for h in jr], (k, [h["id"] for h in pr], [h["id"] for h in jr])
    for a, b in zip(pr, jr):
        assert (a["name"], a["dir"], a["state"], a["i"]) == (b["name"], b["dir"], b["state"], b["i"]), (k, a, b)
        assert [p[0] for p in a["pts"]] == [p[0] for p in b["pts"]], (k, a, b)
        for x, y in zip([a["entry"], a["stop"], a["target"]] + [p[1] for p in a["pts"]], [b["entry"], b["stop"], b["target"]] + [p[1] for p in b["pts"]]):
            assert abs(x - y) <= 1e-9 * max(1.0, abs(x)), (k, a, b)
        found[a["id"]] = found.get(a["id"], 0) + 1
        if k < N_WALK:
            found_walk[a["id"]] = found_walk.get(a["id"], 0) + 1
        hits += 1
assert set(found) == set(P.PIC_MA_NAMES), sorted(set(P.PIC_MA_NAMES) - set(found))   # every id compared at least once, not an empty parity
print("test_pic_ma_js_parity: OK", len(cases), "cases,", hits, "hits compared; on the", N_WALK, "random walks:", dict(sorted(found_walk.items())))
