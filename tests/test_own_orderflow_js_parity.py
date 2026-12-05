"""Own order flow: the chart port (modules/ws/21h_own_of.js) gives what modules/own_orderflow.py gives on the same random inputs:
order blocks (zone, strength, mitigated), nearest level, volume profile and absorption. Also checks the part stays descriptive
(no entry / stop / size / ledger plan). Runs node.
Run: PYTHONPATH=. python3 tests/test_own_orderflow_js_parity.py"""
import json
import os
import random
import subprocess
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from modules import own_orderflow as OF  # noqa: E402

js = open(os.path.join(ROOT, "modules", "ws", "21h_own_of.js"), encoding="utf8").read()
core = js[js.index("const OOF_K"):js.index("/* OOF-END */")]


def candles(seed, n=400):
    rnd = random.Random(seed)
    out, c = [], 100.0
    for _ in range(n):
        o = c
        c = max(1.0, o + rnd.gauss(0, 1.0) + (rnd.random() < 0.08) * rnd.choice([-1, 1]) * rnd.uniform(2, 6))
        out.append([round(o, 4), round(max(o, c) + abs(rnd.gauss(0, 0.5)), 4), round(min(o, c) - abs(rnd.gauss(0, 0.5)), 4),
                    round(c, 4), round(rnd.uniform(10, 1000), 2)])
    return out


def trades(seed, n=3000):
    rnd = random.Random(seed)
    out, ts, p = [], 1_700_000_000.0, 100.0
    for i in range(n):
        ts += rnd.uniform(0.05, 3.0)
        if rnd.random() < 0.3:
            p += rnd.choice([-0.01, 0.01])
        q = rnd.uniform(0.1, 2.0) * (25 if rnd.random() < 0.04 else 1)
        out.append({"ts": round(ts, 3), "price": round(p, 2), "size": round(q, 4), "side": rnd.choice(["buy", "sell", "Buy", "Sell"])})
    return out


def run_js(payload):
    prog = core + "\nconst I = JSON.parse(require('fs').readFileSync(0, 'utf8'));\n" + """
const out = I.map(c => { const D = c.D.map(r => ({o:r[0], h:r[1], l:r[2], c:r[3], v:r[4]}));
  const ob = oofOrderBlocks(D), A = oofAtr(D, 14), atr = A[A.length-1], lv = [];
  ob.filter(z => !z.mitigated).forEach(z => lv.push(z.zone_high, z.zone_low));
  return {ob, atr, up:oofNearest(D[D.length-1].c, "up", lv, atr), dn:oofNearest(D[D.length-1].c, "down", lv, atr),
    vp:oofVolumeProfile(c.T, 0.01), ab:oofAbsorption(c.T, {tick:0.01, rangePct:0.05})}; });
process.stdout.write(JSON.stringify(out));"""
    r = subprocess.run(["node", "-e", prog], input=json.dumps(payload), capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout)


def close(a, b, tol=1e-6):
    return abs(float(a) - float(b)) <= tol


cases = [{"D": candles(s), "T": trades(s)} for s in range(8)]
res = run_js(cases)
ob_n = ab_n = 0
for case, J in zip(cases, res):
    df = pd.DataFrame(case["D"], columns=["open", "high", "low", "close", "volume"])
    P = OF.order_blocks(df)
    assert len(P) == len(J["ob"]), (len(P), len(J["ob"]))
    for p, j in zip(P, J["ob"]):
        for k in ("ts_index", "impulse_index", "side", "mitigated"):
            assert p[k] == j[k], (k, p, j)
        assert close(p["zone_high"], j["zone_high"]) and close(p["zone_low"], j["zone_low"]), (p, j)
        assert close(p["strength_pct"], j["strength_pct"], 0.11), (p, j)
    ob_n += len(P)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - df["close"].shift()).abs(), (df["low"] - df["close"].shift()).abs()], axis=1).max(axis=1)
    atr = float(tr.rolling(14, min_periods=14).mean().iloc[-1])
    assert close(atr, J["atr"], 1e-9), (atr, J["atr"])
    lv = [x for z in P if not z["mitigated"] for x in (z["zone_high"], z["zone_low"])]
    for d, key in (("up", "up"), ("down", "dn")):
        p, j = OF.nearest_target(float(df["close"].iloc[-1]), d, lv, atr), J[key]
        assert (p is None) == (j is None), (d, p, j)
        if p:
            assert close(p["level"], j["level"]) and close(p["distance_atr"], j["distance_atr"], 0.011), (p, j)
    t = pd.DataFrame(case["T"])
    vp = OF.volume_profile(t, 0.01)
    assert close(vp["poc"], J["vp"]["poc"]) and close(vp["total"], J["vp"]["total"], 1e-6), (vp["poc"], J["vp"]["poc"])
    assert len(vp["bins"]) == len(J["vp"]["bins"]) and len(vp["big"]) == len(J["vp"]["big"])
    for p, j in zip(vp["bins"], J["vp"]["bins"]):
        assert close(p["price"], j["price"]) and close(p["vol"], j["vol"], 1e-6) and close(p["delta"], j["delta"], 1e-6) and p["big"] == j["big"], (p, j)
    ab = OF.absorption_events(t, tick=0.01)
    assert len(ab) == len(J["ab"]), (len(ab), len(J["ab"]))
    for p, j in zip(ab, J["ab"]):
        assert close(p["ts"], j["ts"]) and close(p["level"], j["level"]) and p["side"] == j["side"] and p["prints"] == j["prints"], (p, j)
        assert close(p["strength_pct"], j["strength_pct"], 0.011) and close(p["ratio_vs_median"], j["ratio_vs_median"], 0.011), (p, j)
    ab_n += len(ab)
assert ob_n > 20, ob_n
print(f"ok parity: {ob_n} order blocks, {ab_n} absorption events, 8 profiles, 16 nearest levels")

# descriptive only: the part never makes a plan, an order or a ledger entry
low = js.lower()
for bad in ("ledgeradd", "entry:", "stop:", "sl:", "tps", "placeorder", "qty", "position size"):
    assert bad not in low, bad
for ind in ("oob", "olv", "ovp", "oab"):
    help_src = open(os.path.join(ROOT, "modules", "ws", "10_feeds_charts_math.js"), encoding="utf8").read()
    panel_src = open(os.path.join(ROOT, "modules", "ws", "22_panels.js"), encoding="utf8").read()
    assert f'{ind}:["Descriptive only, NOT a trade signal' in help_src, ind
    assert f'{{id:"{ind}"' in panel_src and f'["{ind}","flow",0,' in panel_src, ind
print("ok descriptive only: no plan / order / ledger code; 4 indicators listed with the 'not a trade signal' note")
