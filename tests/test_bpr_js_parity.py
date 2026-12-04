"""BPR: the chart port (modules/ws/21g_bpr.js: bprFind + bprPlanAt) gives exactly what modules/bpr.py gives, on random candles. Runs node.
Run: PYTHONPATH=. python3 tests/test_bpr_js_parity.py"""
import json
import os
import random
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import bpr as B  # noqa: E402

js = open(os.path.join(ROOT, "modules", "ws", "21g_bpr.js"), encoding="utf8").read()
core = js[js.index("const BPR_K"):js.index("/* BPR-END */")]
i = js.index("bprPlanAt(z){")
plan_src = js[i + len("bprPlanAt(z)"):js.rindex("\n});")].rstrip().rstrip(",")


def candles(seed, n=400):
    rnd = random.Random(seed)
    out, c = [], 100.0
    for _ in range(n):
        o = c
        c = max(1.0, o + rnd.gauss(0, 1.2) + (rnd.random() < 0.08) * rnd.choice([-1, 1]) * rnd.uniform(2, 5))   # some gaps
        h = max(o, c) + abs(rnd.gauss(0, 0.6))
        l_ = min(o, c) - abs(rnd.gauss(0, 0.6))
        out.append([round(o, 4), round(h, 4), round(l_, 4), round(c, 4)])
    return out


total = 0
for seed in range(12):
    D = candles(seed)
    o, h, l_, c = ([r[k] for r in D] for k in range(4))
    py = B.find(o, h, l_, c)
    py_plans = [B.plan_at_formation(z, h, l_, c) if z["i2"] >= 13 else None for z in py]
    prog = core + "\nconst bprPlanAt = function(z)" + plan_src + ";\nconst D = " + json.dumps([{"o": r[0], "h": r[1], "l": r[2], "c": r[3]} for r in D]) + \
        ";\nconst Z = bprFind(D); const P = Z.map(z => z.i2 >= 13 ? bprPlanAt.call({data: D}, z) : null);\nconsole.log(JSON.stringify({Z, P}));"
    r = subprocess.run(["node", "-e", prog], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]
    out = json.loads(r.stdout)
    assert len(out["Z"]) == len(py), (seed, len(out["Z"]), len(py))
    for a, b in zip(py, out["Z"]):
        for k in ("i1", "i2", "side", "state", "t", "b"):
            assert a[k] == b[k], (seed, k, a, b)
        for k in ("lo", "hi"):
            assert abs(a[k] - b[k]) < 1e-9, (seed, k, a, b)
        assert (a["plan"] is None) == (b["plan"] is None), (seed, a, b)
        if a["plan"]:
            for k in ("entry", "stop"):
                assert abs(a["plan"][k] - b["plan"][k]) < 1e-9, (seed, k, a["plan"], b["plan"])
            assert all(abs(x - y) < 1e-9 for x, y in zip(a["plan"]["tps"], b["plan"]["tps"])), (seed, a["plan"], b["plan"])
    for a, b in zip(py_plans, out["P"]):
        if a and b:
            assert abs(a["entry"] - b["entry"]) < 1e-9 and abs(a["stop"] - b["stop"]) < 1e-9 and all(abs(x - y) < 1e-9 for x, y in zip(a["tps"], b["tps"])), (seed, a, b)
    total += len(py)
assert total > 30, total   # the random candles really produce BPRs (fresh, tested and broken)
print("ok bpr js parity: %d BPRs on 12 random series identical in JS and Python" % total)
