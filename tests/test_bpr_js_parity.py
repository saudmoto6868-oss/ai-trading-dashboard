"""BPR: the chart port (modules/ws/21g_bpr.js) gives exactly what modules/bpr.py gives, on random candles: zones of both kinds (with their
life and plan), the dimensions / grade with a higher-timeframe context, both plan modes, and the READY list. Runs node.
Run: PYTHONPATH=. python3 tests/test_bpr_js_parity.py"""
import json
import os
import random
import subprocess
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import bpr as B  # noqa: E402

js = open(os.path.join(ROOT, "modules", "ws", "21g_bpr.js"), encoding="utf8").read()
core = js[js.index("const BPR_K"):js.index("/* BPR-END */")]


def candles(seed, n=400, start=100.0, drift=0.0):
    rnd = random.Random(seed)
    out, c = [], start
    for _ in range(n):
        o = c
        c = max(1.0, o + drift + rnd.gauss(0, 1.2) + (rnd.random() < 0.08) * rnd.choice([-1, 1]) * rnd.uniform(2, 5))
        out.append([round(o, 4), round(max(o, c) + abs(rnd.gauss(0, 0.6)), 4), round(min(o, c) - abs(rnd.gauss(0, 0.6)), 4), round(c, 4)])
    return out


def df(rows):
    return pd.DataFrame(rows, columns=["open", "high", "low", "close"])


def close(a, b, tol=1e-9):
    return abs(a - b) < tol


zones_n, ready_n = 0, 0
for seed in range(10):
    D = candles(seed)
    Hd = candles(seed + 100, n=200, drift=(0.3 if seed % 2 else -0.3))   # a trending higher timeframe
    o, h, l_, c = ([r[k] for r in D] for k in range(4))
    hx = B.htf_context(*([r[k] for r in Hd] for k in range(4)))
    atr = B.atr_series(h, l_, c)
    py = {}
    for kind in ("fvg", "ifvg"):
        zs = B.find(o, h, l_, c, kind=kind)
        py[kind] = [{"z": z, "f": B.features(z, o, h, l_, c, atr=atr, htf=hx), "ce": B.plan_at_formation(z, h, l_, c, mode="ce", atr=atr)} for z in zs]
    py_ready = B.ready(df(D), "15m", htf_df=df(Hd), min_grade="C")
    J = lambda rows: json.dumps([{"o": r[0], "h": r[1], "l": r[2], "c": r[3]} for r in rows])  # noqa: E731
    prog = core + "\nconst D = " + J(D) + ", Hd = " + J(Hd) + """;
const hx = bprHtf(Hd), atr = bprAtr(D), out = {hx};
["fvg", "ifvg"].forEach(kind => { out[kind] = bprFind(D, kind).map(z => ({z, f: bprFeatures(z, D, atr, hx), ce: bprPlan(z, D, atr, "ce")})); });
out.ready = bprReady(D, "15m", hx, "edge", "C");
console.log(JSON.stringify(out));"""
    r = subprocess.run(["node", "-e", prog], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]
    out = json.loads(r.stdout)
    assert out["hx"]["bias"] == hx["bias"] and len(out["hx"]["zones"]) == len(hx["zones"]), (seed, out["hx"]["bias"], hx["bias"])
    for a, b in zip(hx["zones"], out["hx"]["zones"]):
        assert a["side"] == b["side"] and close(a["lo"], b["lo"]) and close(a["hi"], b["hi"]) and a["what"] == b["what"], (seed, a, b)
    for kind in ("fvg", "ifvg"):
        assert len(out[kind]) == len(py[kind]), (seed, kind, len(out[kind]), len(py[kind]))
        for a, b in zip(py[kind], out[kind]):
            za, zb = a["z"], b["z"]
            for k in ("kind", "i1", "i2", "side", "state", "t", "b"):
                assert za[k] == zb[k], (seed, kind, k, za, zb)
            assert close(za["lo"], zb["lo"]) and close(za["hi"], zb["hi"]) and (za["plan"] is None) == (zb["plan"] is None), (seed, za, zb)
            for pa, pb in ((za["plan"], zb["plan"]), (a["ce"], b["ce"])):
                if pa:
                    assert close(pa["entry"], pb["entry"]) and close(pa["stop"], pb["stop"]) and all(close(x, y) for x, y in zip(pa["tps"], pb["tps"])), (seed, pa, pb)
            assert a["f"] == b["f"], (seed, kind, a["f"], b["f"])
        zones_n += len(py[kind])
    assert len(out["ready"]) == len(py_ready), (seed, len(out["ready"]), len(py_ready))
    for a, b in zip(py_ready, out["ready"]):
        assert (a["kind"], a["side"], a["grade"], a["points"], a["i2"], a["tf"]) == (b["kind"], b["side"], b["grade"], b["points"], b["i2"], b["tf"]), (seed, a, b)
        assert close(a["plan"]["entry"], b["plan"]["entry"]) and abs(a["dist_atr"] - b["dist_atr"]) < 0.006 and a["why_ar"] == b["why_ar"], (seed, a, b)
        assert b["htf"] == "4H" and a["htf"] == "4h"
    ready_n += len(py_ready)
assert zones_n > 100, zones_n
print("ok bpr js parity: %d zones (both kinds) with grades + %d ready trades identical in JS and Python" % (zones_n, ready_n))
